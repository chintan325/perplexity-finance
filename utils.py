import zoneinfo
from datetime import datetime
IST = zoneinfo.ZoneInfo("Asia/Kolkata")

def to_ist_str(dt: datetime) -> str:
    return dt.astimezone(IST).strftime("%Y-%m-%d %H:%M")
