from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Any, Dict


@dataclass
class Event:
    source: str
    event_type: str
    severity: str
    message: str
    timestamp: datetime
    metadata: Dict[str, Any]

    def to_dict(self):
        data = asdict(self)
        data["timestamp"] = self.timestamp.isoformat()
        return data