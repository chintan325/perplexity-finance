from fastapi import APIRouter
from sqlalchemy import select, desc
from ..db import async_session
from ..models import PanelSnapshot

router = APIRouter()

@router.get("/latest")
async def latest_panels():
    async with async_session() as s:
        q = await s.execute(select(PanelSnapshot).order_by(desc(PanelSnapshot.id)).limit(1))
        row = q.scalar_one_or_none()
        return {} if not row else row.payload
