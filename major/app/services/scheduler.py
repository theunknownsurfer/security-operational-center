import time
from app.config import settings
from app.services.monitoring import run_monitoring_cycle


def start_scheduler():
    while True:
        run_monitoring_cycle()
        time.sleep(settings.poll_interval)