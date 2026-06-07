import json
from app.storage.database import get_connection, init_db
from app.models.event import Event
from app.models.alert import Alert


class Repository:
    def __init__(self):
        init_db()

    def save_event(self, event: Event):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO events (source, event_type, severity, message, timestamp, metadata)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            event.source,
            event.event_type,
            event.severity,
            event.message,
            event.timestamp.isoformat(),
            json.dumps(event.metadata)
        ))
        conn.commit()
        conn.close()

    def save_alert(self, alert: Alert):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO alerts (title, description, severity, timestamp, source_event_type)
            VALUES (?, ?, ?, ?, ?)
        """, (
            alert.title,
            alert.description,
            alert.severity,
            alert.timestamp.isoformat(),
            alert.source_event_type
        ))
        conn.commit()
        conn.close()

    def get_all_events(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM events ORDER BY id DESC LIMIT 100")
        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]

    def get_all_alerts(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM alerts ORDER BY id DESC LIMIT 100")
        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]