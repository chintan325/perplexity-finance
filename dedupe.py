from sqlalchemy import select
from ..db import async_session
from ..models import Article

async def filter_new(items):
    hashes = [i["content_hash"] for i in items]
    new = []
    async with async_session() as s:
        existing = set(r[0] for r in (await s.execute(select(Article.content_hash).where(Article.content_hash.in_(hashes)))).all())
        for i in items:
            if i["content_hash"] not in existing:
                new.append(i)
    return new
