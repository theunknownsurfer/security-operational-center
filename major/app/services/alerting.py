from app.models.alert import Alert


def send_alert(alert: Alert):
    print(f"[ALERT] {alert.severity.upper()} - {alert.title}: {alert.description}")