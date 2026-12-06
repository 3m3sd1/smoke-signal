const form = document.querySelector("#settings");
const port = document.querySelector("#port");
const token = document.querySelector("#token");
const saveButton = document.querySelector("#save");
const testButton = document.querySelector("#test");
const disableButton = document.querySelector("#disable");
const status = document.querySelector("#status");

const descriptions = {
  disabled: "Adapter disabled.",
  configured: "Site tracking is enabled.",
  connected: "Connected. The desktop client accepted the request.",
  offline: "Could not reach the desktop client. Check that its local adapter is running on this port.",
  busy: "The desktop client is busy. Try again shortly.",
  unauthorized: "The desktop client rejected the token. Enter the adapter token from the desktop client.",
  rejected: "The desktop client rejected the request. Check the adapter port and desktop version.",
};

let configured = false;

async function request(message) {
  saveButton.disabled = testButton.disabled = disableButton.disabled = true;
  try {
    const result = await chrome.runtime.sendMessage(message);
    if (result.error) {
      status.textContent = result.error;
      return;
    }
    configured = result.configured;
    if (message.action !== "test-connection") port.value = result.port;
    if (message.action === "save-settings" || message.action === "disable") token.value = "";
    status.textContent = descriptions[result.status];
  } catch {
    status.textContent = "Could not reach the Smoke Signal extension. Reopen its options and try again.";
  } finally {
    saveButton.disabled = false;
    testButton.disabled = disableButton.disabled = !configured;
  }
}

form.addEventListener("submit", (submit) => {
  submit.preventDefault();
  request({action: "save-settings", port: port.valueAsNumber, token: token.value.trim()});
});
testButton.addEventListener("click", () => request({action: "test-connection"}));
disableButton.addEventListener("click", () => request({action: "disable"}));
request({action: "get-settings"});
