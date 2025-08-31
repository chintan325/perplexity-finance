from datetime import datetime
import zoneinfo
IST = zoneinfo.ZoneInfo("Asia/Kolkata")

def derive_alerts(panels):
    alerts = []
    for n in panels.get("global_news", []) + panels.get("india_news", []):
        if n.get("impact_window") == "intraday" and float(n.get("confidence",0)) >= 0.7:
            alerts.append({
                "level": "info",
                "title": n["headline"],
                "reason": f"High-impact news ({n['source']})",
                "created_ist": datetime.now(IST).isoformat()
            })
    return alerts
