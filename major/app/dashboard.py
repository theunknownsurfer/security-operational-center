from fastapi.responses import HTMLResponse


def get_dashboard_html():
    return HTMLResponse("""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
        <title>SOC Dashboard</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background:
                    radial-gradient(circle at top left, rgba(0,255,255,0.12), transparent 25%),
                    radial-gradient(circle at top right, rgba(59,130,246,0.10), transparent 25%),
                    linear-gradient(135deg, #020617, #0f172a, #111827);
                color: #e5f3ff;
                min-height: 100vh;
            }

            .container {
                width: 92%;
                max-width: 1400px;
                margin: 0 auto;
                padding: 30px 0 50px;
            }

            .header {
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 28px;
                flex-wrap: wrap;
                gap: 15px;
            }

            .title {
                font-size: 46px;
                font-weight: 800;
                letter-spacing: 0.5px;
                color: #f8fafc;
                text-shadow: 0 0 12px rgba(56, 189, 248, 0.35);
            }

            .subtitle {
                font-size: 15px;
                color: #94a3b8;
                margin-top: 8px;
            }

            .status-box {
                background: rgba(15, 23, 42, 0.72);
                border: 1px solid rgba(56, 189, 248, 0.18);
                box-shadow: 0 0 18px rgba(56, 189, 248, 0.08);
                padding: 14px 18px;
                border-radius: 16px;
                min-width: 220px;
            }

            .status-live {
                display: flex;
                align-items: center;
                gap: 10px;
                font-weight: 600;
                color: #67e8f9;
            }

            .dot {
                width: 10px;
                height: 10px;
                border-radius: 50%;
                background: #22c55e;
                box-shadow: 0 0 12px #22c55e;
                animation: pulse 1.5s infinite;
            }

            @keyframes pulse {
                0% { transform: scale(1); opacity: 1; }
                50% { transform: scale(1.25); opacity: 0.7; }
                100% { transform: scale(1); opacity: 1; }
            }

            .metrics {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
                gap: 18px;
                margin-bottom: 26px;
            }

            .card {
                background: rgba(15, 23, 42, 0.72);
                border: 1px solid rgba(148, 163, 184, 0.12);
                border-radius: 20px;
                padding: 22px;
                box-shadow: 0 12px 30px rgba(0, 0, 0, 0.30);
                backdrop-filter: blur(10px);
            }

            .metric-card {
                position: relative;
                overflow: hidden;
            }

            .metric-card::before {
                content: "";
                position: absolute;
                inset: 0;
                background: linear-gradient(90deg, rgba(56,189,248,0.08), transparent);
                pointer-events: none;
            }

            .metric-label {
                color: #94a3b8;
                font-size: 14px;
                margin-bottom: 12px;
            }

            .metric-value {
                font-size: 34px;
                font-weight: 800;
                color: #f8fafc;
            }

            .metric-note {
                margin-top: 8px;
                font-size: 13px;
                color: #67e8f9;
            }

            .grid {
                display: grid;
                grid-template-columns: 1.2fr 1fr;
                gap: 20px;
            }

            .panel-title {
                font-size: 22px;
                font-weight: 700;
                color: #38bdf8;
                margin-bottom: 18px;
            }

            table {
                width: 100%;
                border-collapse: collapse;
            }

            th, td {
                text-align: left;
                padding: 14px 12px;
                border-bottom: 1px solid rgba(148, 163, 184, 0.12);
                font-size: 14px;
            }

            th {
                color: #93c5fd;
                font-weight: 700;
                background: rgba(255,255,255,0.02);
            }

            tr:hover {
                background: rgba(56, 189, 248, 0.04);
            }

            .badge {
                display: inline-block;
                padding: 6px 12px;
                border-radius: 999px;
                font-size: 12px;
                font-weight: 700;
                letter-spacing: 0.3px;
            }

            .low {
                background: rgba(34, 197, 94, 0.18);
                color: #86efac;
                border: 1px solid rgba(34, 197, 94, 0.25);
            }

            .medium {
                background: rgba(245, 158, 11, 0.18);
                color: #fcd34d;
                border: 1px solid rgba(245, 158, 11, 0.25);
            }

            .high {
                background: rgba(239, 68, 68, 0.18);
                color: #fca5a5;
                border: 1px solid rgba(239, 68, 68, 0.25);
            }

            .event-list {
                display: flex;
                flex-direction: column;
                gap: 12px;
            }

            .event-item {
                padding: 14px;
                border-radius: 14px;
                background: rgba(255,255,255,0.03);
                border: 1px solid rgba(148, 163, 184, 0.10);
            }

            .event-top {
                display: flex;
                justify-content: space-between;
                gap: 10px;
                margin-bottom: 8px;
                flex-wrap: wrap;
            }

            .event-source {
                font-weight: 700;
                color: #e2e8f0;
            }

            .event-type {
                color: #38bdf8;
                font-size: 13px;
            }

            .event-message {
                color: #cbd5e1;
                font-size: 14px;
                line-height: 1.5;
            }

            .footer-note {
                margin-top: 20px;
                color: #64748b;
                font-size: 13px;
                text-align: right;
            }

            @media (max-width: 980px) {
                .grid {
                    grid-template-columns: 1fr;
                }

                .title {
                    font-size: 34px;
                }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <div>
                    <div class="title">Security Operations Centre</div>
                    <div class="subtitle">Continuous Threat Monitoring & Incident Visibility Dashboard</div>
                </div>
                <div class="status-box">
                    <div class="status-live">
                        <span class="dot"></span>
                        <span>System Live Monitoring</span>
                    </div>
                    <div class="subtitle" style="margin-top:8px;">Auto-refreshes every 10 seconds</div>
                </div>
            </div>

            <div class="metrics">
                <div class="card metric-card">
                    <div class="metric-label">Total Events</div>
                    <div class="metric-value" id="total-events">0</div>
                    <div class="metric-note">Monitored system activity</div>
                </div>

                <div class="card metric-card">
                    <div class="metric-label">Total Alerts</div>
                    <div class="metric-value" id="total-alerts">0</div>
                    <div class="metric-note">Threat detections raised</div>
                </div>

                <div class="card metric-card">
                    <div class="metric-label">High Severity Alerts</div>
                    <div class="metric-value" id="high-alerts">0</div>
                    <div class="metric-note">Critical analyst attention</div>
                </div>

                <div class="card metric-card">
                    <div class="metric-label">Monitoring Status</div>
                    <div class="metric-value" style="font-size: 28px;">ACTIVE</div>
                    <div class="metric-note">Collectors and detection engine online</div>
                </div>
            </div>

            <div class="grid">
                <div class="card">
                    <div class="panel-title">Recent Alerts</div>
                    <div style="overflow-x:auto;">
                        <table>
                            <thead>
                                <tr>
                                    <th>Title</th>
                                    <th>Severity</th>
                                    <th>Source Type</th>
                                    <th>Time</th>
                                </tr>
                            </thead>
                            <tbody id="alerts-body">
                                <tr>
                                    <td colspan="4">Loading alerts...</td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>

                <div class="card">
                    <div class="panel-title">Recent Events</div>
                    <div class="event-list" id="events-list">
                        <div class="event-item">Loading events...</div>
                    </div>
                </div>
            </div>

            <div class="footer-note">
                SOC dashboard connected to FastAPI backend endpoints
            </div>
        </div>

        <script>
            async function loadDashboardData() {
                try {
                    const alertsResponse = await fetch('/alerts');
                    const eventsResponse = await fetch('/events');

                    const alerts = await alertsResponse.json();
                    const events = await eventsResponse.json();

                    document.getElementById('total-events').innerText = events.length;
                    document.getElementById('total-alerts').innerText = alerts.length;

                    const highAlerts = alerts.filter(alert => (alert.severity || '').toLowerCase() === 'high').length;
                    document.getElementById('high-alerts').innerText = highAlerts;

                    const alertsBody = document.getElementById('alerts-body');
                    if (alerts.length === 0) {
                        alertsBody.innerHTML = '<tr><td colspan="4">No alerts detected yet</td></tr>';
                    } else {
                        alertsBody.innerHTML = alerts.slice(0, 8).map(alert => `
                            <tr>
                                <td>${alert.title || 'N/A'}</td>
                                <td><span class="badge ${(alert.severity || 'low').toLowerCase()}">${alert.severity || 'low'}</span></td>
                                <td>${alert.source_event_type || 'N/A'}</td>
                                <td>${alert.timestamp || 'N/A'}</td>
                            </tr>
                        `).join('');
                    }

                    const eventsList = document.getElementById('events-list');
                    if (events.length === 0) {
                        eventsList.innerHTML = '<div class="event-item">No events collected yet</div>';
                    } else {
                        eventsList.innerHTML = events.slice(0, 6).map(event => `
                            <div class="event-item">
                                <div class="event-top">
                                    <div>
                                        <div class="event-source">${event.source || 'unknown source'}</div>
                                        <div class="event-type">${event.event_type || 'unknown event'}</div>
                                    </div>
                                    <div>
                                        <span class="badge ${(event.severity || 'low').toLowerCase()}">${event.severity || 'low'}</span>
                                    </div>
                                </div>
                                <div class="event-message">${event.message || 'No message available'}</div>
                            </div>
                        `).join('');
                    }
                } catch (error) {
                    console.error('Dashboard fetch error:', error);
                }
            }

            loadDashboardData();
            setInterval(loadDashboardData, 10000);
        </script>
    </body>
    </html>
    """)