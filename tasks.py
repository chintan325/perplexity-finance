import os, yaml, asyncio
from celery import Celery
from .db import engine
from .models import Article, PanelSnapshot
from .ingest.fetchers import gather_all
from .ingest.normalize import to_news_item
from .ingest.dedupe import filter_new
from .macro.calendar import build_macro_events
from .flows.india import fetch_fii_dii
from .ai.summarize import build_payload, call_llm
import redis

celery = Celery(__name__, broker=os.getenv("REDIS_URL", "redis://redis:6379/0"))
celery.conf.timezone = "Asia/Kolkata"
pub = redis.Redis.from_url(os.getenv("REDIS_URL", "redis://redis:6379/0"))

@celery.task
def refresh_panels():
    feeds = yaml.safe_load(open("backend/app/ingest/sources.yaml"))['rss']
    items = asyncio.get_event_loop().run_until_complete(gather_all(feeds))
    new_items = asyncio.get_event_loop().run_until_complete(filter_new(items))
    with engine.begin() as conn:
        for it in new_items:
            conn.execute(Article.__table__.insert().values(**it))
    india = [to_news_item(i) for i in items if "Moneycontrol" in i["source"] or "LiveMint" in i["source"] or "Business Standard" in i["source"]]
    global_ = [to_news_item(i) for i in items if i not in india]
    macro = asyncio.get_event_loop().run_until_complete(build_macro_events())
    fii = asyncio.get_event_loop().run_until_complete(fetch_fii_dii())
    flows = {**fii, "fx": {}, "rates": {}, "vol": {}}
    payload = build_payload(global_, india, macro, flows, [])
    final_json = call_llm(payload)
    with engine.begin() as conn:
        conn.execute(PanelSnapshot.__table__.insert().values(payload=final_json))
    try:
        pub.publish("panels:latest", final_json)
    except Exception:
        pass
    return {"ok": True, "articles": len(items)}

celery.conf.beat_schedule = {
  'refresh-every-15m': {'task': 'app.tasks.refresh_panels', 'schedule': 900.0}
}
