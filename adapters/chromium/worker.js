const STATE_KEY = "smokeSignalSites";
const ALARM = "smoke-signal-sites";
const LEGACY_STATE_KEY = "smokeSignalDownloads";
const LEGACY_ALARM = "smoke-signal-downloads";
const DEFAULT_PORT = 8788;
const MINUTE = 60_000;
const AUTH_RETRY_DELAY = 5 * MINUTE;
const MAX_EVENT_AGE = 5 * MINUTE;
const MAX_QUEUE = 128;

function browserApp() {
  const brands = navigator.userAgentData?.brands ?? [];
  if (brands.some(({brand}) => brand === "Microsoft Edge") || /\bEdg\//.test(navigator.userAgent)) {
    return "edge";
  }
  return brands.some(({brand}) => brand === "Google Chrome") ? "chrome" : "chromium";
}

const APP_NAMES = {edge: "Microsoft Edge", chrome: "Google Chrome", chromium: "Chromium"};

// The contract asks every event for the app's name and its 32 by 32 logo.
async function appIdentity() {
  const app = browserApp();
  const image = await fetch(chrome.runtime.getURL(`logos/${app}.png`));
  return {name: APP_NAMES[app], logo: btoa(String.fromCharCode(...new Uint8Array(await image.arrayBuffer())))};
}

// Serialize state changes so queued observations and delivery stay in order.
let pending = Promise.resolve();
function ordered(task) {
  const result = pending.then(task);
  pending = result.catch(() => {});
  return result;
}

async function readState() {
  const stored = await chrome.storage.local.get([STATE_KEY, LEGACY_STATE_KEY]);
  const legacy = stored[LEGACY_STATE_KEY];
  const state = stored[STATE_KEY] ?? {
    source: legacy?.source ?? `chromium-${crypto.randomUUID()}`,
    port: legacy?.port ?? DEFAULT_PORT,
    token: legacy?.token ?? "",
    lastHostname: "",
    queue: [],
    retryAt: 0,
    retryCount: 0,
    status: legacy?.token ? "configured" : "disabled",
  };
  if (legacy) {
    await save(state);
    await chrome.storage.local.remove(LEGACY_STATE_KEY);
    await chrome.alarms.clear(LEGACY_ALARM);
  }
  return state;
}

function save(state) {
  return chrome.storage.local.set({[STATE_KEY]: state});
}

function event(state, kind, text, occurredAt = new Date().toISOString()) {
  return {
    version: 1,
    source: state.source.replace(/^chromium-/, `${browserApp()}-`),
    event_id: crypto.randomUUID(),
    kind,
    occurred_at: occurredAt,
    text,
  };
}

async function post(state, payload) {
  const code = await postOnce(state, {...payload, version: 2, ...await appIdentity()});
  // A client from before version 2 knows no logos.
  return code === 400 ? postOnce(state, {...payload, version: 1}) : code;
}

async function postOnce(state, payload) {
  try {
    const response = await fetch(`http://127.0.0.1:${state.port}/events`, {
      method: "POST",
      headers: {"Authorization": `Bearer ${state.token}`, "Content-Type": "application/json"},
      body: JSON.stringify(payload),
      cache: "no-store",
      credentials: "omit",
      redirect: "error",
      signal: AbortSignal.timeout(3000),
    });
    return response.status;
  } catch {
    return 0;
  }
}

function resultStatus(code) {
  if (code === 202) return "connected";
  if (code === 401) return "unauthorized";
  if (code === 0) return "offline";
  if (code === 408 || code === 429 || code >= 500) return "busy";
  return "rejected";
}

async function schedule(state) {
  if (!state.token || !state.queue.length) {
    await chrome.alarms.clear(ALARM);
    return;
  }
  const when = Math.max(state.retryAt, Date.now() + MINUTE);
  const current = await chrome.alarms.get(ALARM);
  if (!current || current.scheduledTime > when) {
    await chrome.alarms.create(ALARM, {when});
  }
}

async function deliver(state) {
  // Persist IDs before sending. A worker killed after acceptance can safely replay them.
  state.queue = state.queue.filter((item) => Date.now() - Date.parse(item.occurred_at) < MAX_EVENT_AGE);
  await save(state);
  await schedule(state);

  const deadline = Date.now() + 8000;
  while (state.queue.length && state.retryAt <= Date.now() && Date.now() < deadline) {
    const code = await post(state, state.queue[0]);
    state.status = resultStatus(code);
    if (state.status === "offline" || state.status === "busy") {
      const delay = Math.min(2 ** state.retryCount, 4) * MINUTE;
      state.retryAt = Date.now() + delay;
      state.retryCount = Math.min(state.retryCount + 1, 2);
    } else if (code === 401) {
      // Let the user correct the token without losing still-fresh observations.
      state.retryAt = Date.now() + AUTH_RETRY_DELAY;
      state.retryCount = 0;
    } else {
      state.queue.shift();
      state.retryAt = 0;
      state.retryCount = 0;
    }
    await save(state);
  }
  await schedule(state);
}

async function focusedSite(windowId, tabId) {
  const stored = await chrome.storage.local.get([STATE_KEY, LEGACY_STATE_KEY]);
  if (!(stored[STATE_KEY] ?? stored[LEGACY_STATE_KEY])?.token) return;

  const browserWindow = await chrome.windows.getLastFocused({
    populate: true,
    windowTypes: ["normal", "popup"],
  });
  if (!browserWindow.focused || browserWindow.incognito ||
      (windowId !== undefined && browserWindow.id !== windowId)) return;

  const tab = browserWindow.tabs?.find((item) => item.active);
  if (!tab?.url || tab.incognito || (tabId !== undefined && tab.id !== tabId)) return;

  // Tab.url is the last committed URL. Keep its hostname and discard the rest.
  const url = new URL(tab.url);
  if ((url.protocol === "https:" || url.protocol === "http:") && url.hostname) {
    return {hostname: url.hostname, occurredAt: new Date().toISOString()};
  }
}

function observeSite(windowId, tabId, startup = false) {
  // Take the browser snapshot while any earlier network delivery is in progress.
  const observation = focusedSite(windowId, tabId).catch(() => undefined);
  ordered(async () => {
    const site = await observation;
    if (!site && !startup) return;
    const state = await readState();
    if (!state.token) return;
    if (site && site.hostname !== state.lastHostname) {
      state.lastHostname = site.hostname;
      state.queue.push(event(state, "input", `Viewing ${site.hostname}.`, site.occurredAt));
      if (state.queue.length > MAX_QUEUE) state.queue.shift();
    } else if (!startup) {
      return;
    }
    await deliver(state);
  });
}

chrome.tabs.onActivated.addListener(({windowId, tabId}) => {
  observeSite(windowId, tabId);
});
chrome.tabs.onUpdated.addListener((tabId, change, {active, incognito, windowId}) => {
  if (change.url && active && !incognito) observeSite(windowId, tabId);
});
chrome.windows.onFocusChanged.addListener((windowId) => {
  if (windowId !== chrome.windows.WINDOW_ID_NONE) observeSite(windowId);
});

chrome.alarms.onAlarm.addListener(({name}) => {
  if (name === ALARM) ordered(async () => {
    const state = await readState();
    if (state.token) await deliver(state);
  });
});
chrome.runtime.onStartup.addListener(() => observeSite(undefined, undefined, true));
chrome.runtime.onInstalled.addListener(() => observeSite(undefined, undefined, true));

function options(state) {
  return {port: state.port, configured: Boolean(state.token), status: state.status};
}

async function handleOptions(message) {
  const state = await readState();
  if (message.action === "get-settings") return options(state);
  if (message.action === "disable") {
    state.token = "";
    state.lastHostname = "";
    state.queue = [];
    state.retryAt = 0;
    state.retryCount = 0;
    state.status = "disabled";
    await save(state);
    await schedule(state);
  } else if (message.action === "save-settings") {
    const {port, token} = message;
    if (!Number.isInteger(port) || port < 1 || port > 65535 || typeof token !== "string" ||
        (token && (token.length > 1024 || token !== token.trim() || !/^[A-Za-z0-9._~+/-]+=*$/.test(token))) ||
        (!token && !state.token)) {
      return {error: "Enter a port from 1 to 65535 and a valid adapter token."};
    }
    if (port !== state.port) {
      state.lastHostname = "";
      state.queue = [];
    }
    state.port = port;
    state.token = token || state.token;
    state.retryAt = 0;
    state.retryCount = 0;
    state.status = "configured";
    await save(state);
    await schedule(state);
  } else if (message.action === "test-connection") {
    if (!state.token) return {error: "Save your adapter settings before testing."};
    const code = await post(state, event(state, "activity", "Browser adapter connection tested."));
    state.status = resultStatus(code);
    if (code === 202) {
      state.retryAt = 0;
      state.retryCount = 0;
    }
    await save(state);
    await schedule(state);
  }
  return options(state);
}

chrome.runtime.onMessage.addListener((message, sender, respond) => {
  if (sender.url !== chrome.runtime.getURL("options.html")) return false;
  ordered(() => handleOptions(message)).then(respond, () => respond({error: "Could not update adapter settings."}));
  return true;
});
