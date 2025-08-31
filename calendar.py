import asyncio, httpx, zoneinfo
from datetime import datetime
IST = zoneinfo.ZoneInfo("Asia/Kolkata")
UA = {"User-Agent": "Mozilla/5.0 PerplexityFinanceBot/1.0"}

async def _get(url: str):
    async with httpx.AsyncClient(follow_redirects=True, headers=UA, timeout=20) as c:
        r = await c.get(url); r.raise_for_status(); return r.text

async def fetch_rbi_mpc():
    url = "https://rbi.org.in/Scripts/CalendarMPC.aspx"
    try:
        await _get(url)
        return [{
            "event": "RBI MPC", "period_or_meeting": "Next Meeting",
            "actual": "TBD", "consensus": "Not disclosed", "prior": "Not disclosed",
            "deviation_vs_consensus": "TBD",
            "released_ist": datetime.now(IST).strftime("%Y-%m-%d %H:%M"),
            "instant_take": "RBI policy outcome awaited.",
            "likely_market_effect": "Banks/Rate sensitives",
            "confidence": 0.5, "source": "RBI", "url": url
        }]
    except Exception:
        return [{
            "event": "RBI MPC", "period_or_meeting": "Next Meeting",
            "actual": "TBD", "consensus": "Not disclosed", "prior": "Not disclosed",
            "deviation_vs_consensus": "TBD",
            "released_ist": datetime.now(IST).strftime("%Y-%m-%d %H:%M"),
            "instant_take": "RBI calendar fetch failed – placeholder.",
            "likely_market_effect": "Banks/Rate sensitives",
            "confidence": 0.2, "source": "RBI", "url": url
        }]

async def fetch_mospi_upcoming():
    url = "https://mospi.gov.in/release-calendar"
    try:
        await _get(url)
        now = datetime.now(IST).strftime("%Y-%m-%d %H:%M")
        return [{
            "event": f"India {k}", "period_or_meeting": "Upcoming",
            "actual": "TBD", "consensus": "TBD", "prior": "Not disclosed",
            "deviation_vs_consensus": "TBD", "released_ist": now,
            "instant_take": f"Upcoming MOSPI release: {k}.",
            "likely_market_effect": "Nifty/INR sensitivity",
            "confidence": 0.5, "source": "MOSPI", "url": url
        } for k in ["CPI","IIP","WPI","GDP"]]
    except Exception:
        return [{
            "event": "India CPI/IIP/WPI/GDP", "period_or_meeting": "Upcoming",
            "actual": "TBD", "consensus": "TBD", "prior": "Not disclosed",
            "deviation_vs_consensus": "TBD", "released_ist": datetime.now(IST).strftime("%Y-%m-%d %H:%M"),
            "instant_take": "MOSPI calendar fetch failed – placeholder.",
            "likely_market_effect": "Nifty/INR sensitivity",
            "confidence": 0.2, "source": "MOSPI", "url": url
        }]

async def fetch_us_bls_upcoming():
    url = "https://www.bls.gov/schedule/news_release/"
    try:
        await _get(url)
        now = datetime.now(IST).strftime("%Y-%m-%d %H:%M")
        return [{
            "event": f"US {k}", "period_or_meeting": "Upcoming",
            "actual": "TBD", "consensus": "TBD", "prior": "Not disclosed",
            "deviation_vs_consensus": "TBD", "released_ist": now,
            "instant_take": f"Upcoming BLS release: {k}.",
            "likely_market_effect": "US yields/Dollar/Risk",
            "confidence": 0.5, "source": "BLS", "url": url
        } for k in ["Consumer Price Index","Producer Price Index","Employment Situation"]]
    except Exception:
        return [{
            "event": "US CPI/PPI/NFP", "period_or_meeting": "Upcoming",
            "actual": "TBD", "consensus": "TBD", "prior": "Not disclosed",
            "deviation_vs_consensus": "TBD", "released_ist": datetime.now(IST).strftime("%Y-%m-%d %H:%M"),
            "instant_take": "BLS schedule fetch failed – placeholder.",
            "likely_market_effect": "US yields/Dollar/Risk",
            "confidence": 0.2, "source": "BLS", "url": url
        }]

async def build_macro_events():
    rbi, mospi, bls = await asyncio.gather(fetch_rbi_mpc(), fetch_mospi_upcoming(), fetch_us_bls_upcoming())
    return (rbi + mospi + bls)[:20]
