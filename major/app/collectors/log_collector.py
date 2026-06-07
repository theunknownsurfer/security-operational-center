from datetime import datetime
from pathlib import Path

from app.models.event import Event
from app.collectors.base import BaseCollector
from app.config import settings


class LogCollector(BaseCollector):
    def collect(self) -> list[Event]:
        events = []
        log_path = Path(settings.log_file_path)

        if not log_path.exists():
            return []

        try:
            lines = log_path.read_text(encoding="utf-8", errors="ignore").splitlines()[-10:]

            for line in lines:
                events.append(Event(
                    source="log",
                    event_type="log_entry",
                    severity="low",
                    message=line,
                    timestamp=datetime.utcnow(),
                    metadata={"raw_log": line},
                ))
        except Exception as exc:
            events.append(Event(
                source="log",
                event_type="log_error",
                severity="high",
                message=f"Failed to read log file: {exc}",
                timestamp=datetime.utcnow(),
                metadata={},
            ))

        return events