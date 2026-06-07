from datetime import datetime
import psutil

from app.models.event import Event
from app.collectors.base import BaseCollector


class SystemCollector(BaseCollector):
    def collect(self) -> list[Event]:
        events = []

        cpu = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory().percent

        events.append(Event(
            source="system",
            event_type="cpu_usage",
            severity="medium" if cpu > 75 else "low",
            message=f"CPU usage at {cpu}%",
            timestamp=datetime.utcnow(),
            metadata={"cpu": cpu},
        ))

        events.append(Event(
            source="system",
            event_type="memory_usage",
            severity="medium" if memory > 80 else "low",
            message=f"Memory usage at {memory}%",
            timestamp=datetime.utcnow(),
            metadata={"memory": memory},
        ))

        return events