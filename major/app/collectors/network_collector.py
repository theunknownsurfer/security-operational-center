from datetime import datetime
import psutil

from app.models.event import Event
from app.collectors.base import BaseCollector


class NetworkCollector(BaseCollector):
    def collect(self) -> list[Event]:
        events = []

        for conn in psutil.net_connections(kind="inet"):
            if conn.status == "LISTEN":
                port = conn.laddr.port if conn.laddr else None

                events.append(Event(
                    source="network",
                    event_type="open_port",
                    severity="medium",
                    message=f"Listening port detected: {port}",
                    timestamp=datetime.utcnow(),
                    metadata={
                        "port": port,
                        "status": conn.status,
                    },
                ))

        return events