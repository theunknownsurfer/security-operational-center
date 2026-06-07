from datetime import datetime
from app.models.event import Event
from app.detection.rules import detect_rule_based_alerts


def test_high_cpu_alert():
    event = Event(
        source="system",
        event_type="cpu_usage",
        severity="medium",
        message="CPU usage at 95%",
        timestamp=datetime.utcnow(),
        metadata={"cpu": 95},
    )

    alerts = detect_rule_based_alerts([event])
    assert len(alerts) == 1
    assert alerts[0].title == "High CPU Usage"