from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class Alert:
    title: str
    description: str
    severity: str
    timestamp: datetime
    source_event_type: str

    def to_dict(self):
        data = asdict(self)
        data["timestamp"] = self.timestamp.isoformat()
        return data