import asyncio, aiohttp, feedparser, hashlib, zoneinfo
from datetime import datetime

IST = zoneinfo.ZoneInfo("Asia/Kolkata")

async def fetch_rss(session, name, url):
    async with session.get(url, timeout=20) as resp:
        text = await resp.text()
        feed = feedparser.parse(text)
        items = []
        for e in feed.entries[:40]:
            url = e.get('link')
            title = (e.get('title') or '').strip()
            published = e.get('published_parsed') or e.get('updated_parsed')
            if published:
                dt = datetime(*published[:6], tzinfo=zoneinfo.ZoneInfo("UTC")).astimezone(IST)
            else:
                dt = datetime.now(IST)
            key = hashlib.sha256(f"{name}|{title}|{url}".encode()).hexdigest()
            items.append({"source": name, "title": title, "url": url, "published_ist": dt, "content_hash": key})
        return items

async def gather_all(feeds):
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_rss(session, f['name'], f['url']) for f in feeds]
        res = await asyncio.gather(*tasks, return_exceptions=True)
        out = []
        for r in res:
            if isinstance(r, list): out.extend(r)
        return out
