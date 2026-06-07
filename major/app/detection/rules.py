from datetime import datetime
from app.config import settings
from app.models.alert import Alert
from app.models.event import Event


def detect_rule_based_alerts(events: list[Event]) -> list[Alert]:
    alerts = []

    for event in events:
        if event.event_type == "cpu_usage":
            cpu = event.metadata.get("cpu", 0)
            if cpu >= settings.cpu_threshold:
                alerts.append(Alert(
                    title="High CPU Usage",
                    description=f"CPU usage exceeded threshold: {cpu}%",
                    severity="high",
                    timestamp=datetime.utcnow(),
                    source_event_type=event.event_type,
                ))

        elif event.event_type == "memory_usage":
            memory = event.metadata.get("memory", 0)
            if memory >= settings.memory_threshold:
                alerts.append(Alert(
                    title="High Memory Usage",
                    description=f"Memory usage exceeded threshold: {memory}%",
                    severity="high",
                    timestamp=datetime.utcnow(),
                    source_event_type=event.event_type,
                ))

        elif event.event_type == "open_port":
            port = event.metadata.get("port")
            if port in settings.suspicious_ports:
                alerts.append(Alert(
                    title="Suspicious Open Port",
                    description=f"Suspicious listening port detected: {port}",
                    severity="high",
                    timestamp=datetime.utcnow(),
                    source_event_type=event.event_type,
                ))

        elif event.event_type == "log_entry":
            line = event.message.lower()
            suspicious_keywords = ["failed login", "unauthorized", "error", "attack", "denied"]
            if any(keyword in line for keyword in suspicious_keywords):
                alerts.append(Alert(
                    title="Suspicious Log Activity",
                    description=f"Potential threat keyword found in log: {event.message}",
                    severity="medium",
                    timestamp=datetime.utcnow(),
                    source_event_type=event.event_type,
                ))

    return alerts