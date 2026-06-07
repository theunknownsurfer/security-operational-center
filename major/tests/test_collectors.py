from app.collectors.system_collector import SystemCollector


def test_system_collector():
    collector = SystemCollector()
    events = collector.collect()
    assert len(events) >= 2