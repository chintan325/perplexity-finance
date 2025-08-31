import httpx, zoneinfo
from datetime import datetime
IST = zoneinfo.ZoneInfo("Asia/Kolkata")
NSE_BASE = "https://www.nseindia.com"
UA = {"User-Agent": "Mozilla/5.0 PerplexityFinanceBot/1.0"}

async def _session():
    return httpx.AsyncClient(follow_redirects=True, headers=UA, timeout=20)

async def _nse_json(client, path):
    await client.get(NSE_BASE)  # warm-up
    r = await client.get(NSE_BASE + path); r.raise_for_status(); return r.json()

async def fetch_fii_dii():
    async with await _session() as client:
        try:
            data = await _nse_json(client, "/api/fiidiiTradeAll")
            latest = None
            for row in reversed(data.get("data", [])):
                if "cash" in (row.get("category") or "").lower():
                    latest = row; break
            if latest:
                date = latest.get("date") or datetime.now(IST).strftime("%Y-%m-%d")
                def f(x):
                    try: return float(str(x or "0").replace(",",""))
                    except: return 0.0
                return {
                    "fii_dii": {
                        "fii_net_cr": round(f(latest.get("fii_net")),2),
                        "dii_net_cr": round(f(latest.get("dii_net")),2),
                        "date_ist": date, "source": "NSE", "url": NSE_BASE+"/market-data"
                    }
                }
        except Exception:
            pass
    return {"fii_dii": {"fii_net_cr": 0.0, "dii_net_cr": 0.0, "date_ist": datetime.now(IST).strftime("%Y-%m-%d"), "source": "Unavailable", "url": ""}}
