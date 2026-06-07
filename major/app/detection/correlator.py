from datetime import datetime
from app.models.alert import Alert
from app.models.event import Event


def correlate_events(events: list[Event]) -> list[Alert]:
    alerts = []

    failed_log_count = 0
    suspicious_port_found = False

    for event in events:
        if event.event_type == "log_entry" and "failed login" in event.message.lower():
            failed_log_count += 1

        if event.event_type == "open_port" and event.metadata.get("port") in [22, 23, 3389, 4444]:
            suspicious_port_found = True

    if failed_log_count >= 3 and suspicious_port_found:
        alerts.append(Alert(
            title="Correlated Threat Detected",
            description="Multiple failed logins detected along with suspicious open ports.",
            severity="high",
            timestamp=datetime.utcnow(),
            source_event_type="correlation",
        ))

    return alerts