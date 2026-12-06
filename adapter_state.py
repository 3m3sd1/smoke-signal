from collections import OrderedDict, deque
from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import datetime
import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from activity_adapters import AdapterEvent


BUILT_IN_SOURCES = {"codex", "windows-focus"}
SIGNAL_APPS = {"codex", "edge", "chrome", "chromium"}
BROWSER_SOURCE = re.compile(r"(edge|chrome|chromium)-[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}")
SIGNAL_KINDS = {"input", "activity", "reply", "celebrate"}
ACTIVE_PHASES = {"started", "attention"}
CLOSED_PHASES = {"finished", "cancelled"}
LIFECYCLE_KINDS = ACTIVE_PHASES | CLOSED_PHASES
SESSION_FRESHNESS = 30 * 60
ACTIVITY_INTERVAL = 12
MAX_EVENT_IDS = 4096
MAX_OPERATIONS = 1024

Pulse = tuple[str, str | None, str | None]


def _signal_app(source: str) -> str | None:
    if source == "codex":
        return source
    match = BROWSER_SOURCE.fullmatch(source)
    return match[1] if match else None


@dataclass
class _Operation:
    seen_at: float
    phase: str = ""
    lifecycle_at: datetime | None = None
    replies: deque[str] = field(default_factory=lambda: deque(maxlen=16))
    finished_text: str | None = None


class AdapterState:
    """Combine external work with the native Codex pose and publishable signals."""

    def __init__(self, quiet_seconds: float = 300):
        self.quiet_seconds = quiet_seconds
        self._events: OrderedDict[tuple[str, str], None] = OrderedDict()
        self._operations: OrderedDict[tuple[str, str], _Operation] = OrderedDict()
        self._external_active = 0
        self._codex_state: str | None = None
        self._pending_result = False
        self._landed_until = float("-inf")
        self._working_until = float("-inf")
        self._next_activity = float("-inf")
        self._pending_activity: Pulse | None = None

    def _seen(self, event: "AdapterEvent") -> bool:
        if not event.event_id:
            return False
        key = (event.source, event.event_id)
        if key in self._events:
            return True
        self._events[key] = None
        if len(self._events) > MAX_EVENT_IDS:
            self._events.popitem(last=False)
        return False

    def _operation(self, event: "AdapterEvent", now: float) -> _Operation | None:
        if not event.operation_id:
            return None
        key = (event.source, event.operation_id)
        operation = self._operations.get(key)
        if operation is None and (event.kind in LIFECYCLE_KINDS or event.kind == "reply"):
            if len(self._operations) >= MAX_OPERATIONS:
                oldest = next(
                    (key for key, item in self._operations.items() if item.phase not in ACTIVE_PHASES),
                    next(iter(self._operations)),
                )
                del self._operations[oldest]
            operation = self._operations[key] = _Operation(now)
        return operation

    def _refresh(self, event: "AdapterEvent", operation: _Operation, now: float) -> None:
        operation.seen_at = now
        self._operations.move_to_end((event.source, event.operation_id))

    def _activity(self, pulse: Pulse, now: float) -> Pulse | None:
        if now < self._next_activity:
            self._pending_activity = pulse
            return None
        self._next_activity = now + ACTIVITY_INTERVAL
        self._pending_activity = None
        return pulse

    def _signal(
        self, event: "AdapterEvent", operation: _Operation | None, now: float,
    ) -> Pulse | None:
        if operation is not None:
            if (
                operation.phase not in CLOSED_PHASES
                and operation.phase != "expired"
                and (operation.lifecycle_at is None or event.occurred_at >= operation.lifecycle_at)
            ):
                self._refresh(event, operation, now)
            if event.kind == "reply" and event.text:
                if event.text == operation.finished_text:
                    return None
                operation.replies.append(event.text)
        pulse = event.kind, event.text, _signal_app(event.source)
        if event.kind == "activity" and event.text:
            return self._activity(pulse, now)
        return pulse

    def _lifecycle(
        self, event: "AdapterEvent", operation: _Operation, now: float,
    ) -> Pulse | None:
        if operation.phase in CLOSED_PHASES or (
            operation.lifecycle_at is not None and event.occurred_at < operation.lifecycle_at
        ):
            return None
        if operation.phase == "expired" and event.occurred_at == operation.lifecycle_at:
            return None
        operation.phase = event.kind
        operation.lifecycle_at = event.occurred_at
        self._refresh(event, operation, now)
        if event.kind == "cancelled":
            self._working_until = now + self.quiet_seconds
        elif event.kind == "finished":
            self._pending_result = True
            operation.finished_text = event.text
            if event.text and event.text not in operation.replies:
                return "reply", event.text, _signal_app(event.source)
        return None

    def _expire(self, now: float) -> None:
        for key, operation in list(self._operations.items()):
            if now - operation.seen_at < SESSION_FRESHNESS:
                continue
            if operation.phase in ACTIVE_PHASES:
                operation.phase = "expired"
                operation.seen_at = now
            else:
                del self._operations[key]

    def poll(
        self,
        now: float | datetime,
        codex_state: str,
        codex_active: int,
        events: Iterable["AdapterEvent"],
    ) -> tuple[str, int, list[Pulse]]:
        if isinstance(now, datetime):
            now = now.timestamp()
        signals = []
        if self._pending_activity is not None and now >= self._next_activity:
            signals.append(self._pending_activity)
            self._next_activity = now + ACTIVITY_INTERVAL
            self._pending_activity = None
        for event in events:
            if self._seen(event):
                continue
            if event.kind == "celebrate" or event.source in BUILT_IN_SOURCES:
                if event.kind in SIGNAL_KINDS:
                    signals.append((event.kind, event.text, _signal_app(event.source)))
                continue
            operation = self._operation(event, now)
            if event.kind in SIGNAL_KINDS:
                signal = self._signal(event, operation, now)
            elif event.kind in LIFECYCLE_KINDS and operation is not None:
                signal = self._lifecycle(event, operation, now)
            else:
                continue
            if signal is not None:
                signals.append(signal)

        self._expire(now)
        active = sum(item.phase in ACTIVE_PHASES for item in self._operations.values())
        if (
            codex_state == "landed" and self._codex_state != "landed"
            and (active or self._external_active)
        ):
            self._pending_result = True
        self._external_active = active
        self._codex_state = codex_state

        if active or codex_active:
            self._landed_until = float("-inf")
            if active:
                waiting = any(item.phase == "attention" for item in self._operations.values())
                return ("attention" if waiting else "working"), active, signals
            return codex_state, active, signals
        if self._pending_result:
            self._pending_result = False
            self._landed_until = now + self.quiet_seconds
        if now < self._landed_until:
            return "landed", active, signals
        if now < self._working_until and codex_state == "quiet":
            return "working", active, signals
        return codex_state, active, signals
