from app.collectors.system_collector import SystemCollector
from app.collectors.network_collector import NetworkCollector
from app.collectors.log_collector import LogCollector
from app.detection.rules import detect_rule_based_alerts
from app.detection.correlator import correlate_events
from app.storage.repository import Repository
from app.services.alerting import send_alert

repo = Repository()


def run_monitoring_cycle():
    collectors = [
        SystemCollector(),
        NetworkCollector(),
        LogCollector(),
    ]

    all_events = []

    for collector in collectors:
        events = collector.collect()
        all_events.extend(events)

        for event in events:
            repo.save_event(event)

    alerts = detect_rule_based_alerts(all_events)
    alerts.extend(correlate_events(all_events))

    for alert in alerts:
        repo.save_alert(alert)
        send_alert(alert)