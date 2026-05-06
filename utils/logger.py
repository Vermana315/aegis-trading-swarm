"""Logging helpers for a terminal-style execution panel."""

from datetime import datetime, timezone
from typing import List


class ExecutionLogger:
    """Collects agent execution logs for UI display and debugging."""

    def __init__(self) -> None:
        # We keep logs in memory so Streamlit can render them instantly.
        self._messages: List[str] = []

    def log(self, agent_name: str, message: str) -> None:
        """Append one timestamped log message."""
        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        self._messages.append(f"[{timestamp}] [{agent_name}] {message}")

    def dump(self) -> str:
        """Return logs as one terminal-friendly string."""
        return "\n".join(self._messages) if self._messages else "No logs yet."

    def all_messages(self) -> List[str]:
        """Expose raw log messages when needed by other components."""
        return list(self._messages)
