from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Text, Float, DateTime, Boolean
from datetime import datetime

Base = declarative_base()

class Article(Base):
    __tablename__ = "articles"
    id = Column(Integer, primary_key=True)
    source = Column(String(64), index=True)
    title = Column(Text)
    url = Column(String(512), unique=True)
    published_ist = Column(DateTime, index=True)
    content_hash = Column(String(64), unique=True)
    raw = Column(Text)

class PanelSnapshot(Base):
    __tablename__ = "panel_snapshots"
    id = Column(Integer, primary_key=True)
    as_of_ist = Column(DateTime, default=datetime.utcnow)
    payload = Column(Text)

class Alert(Base):
    __tablename__ = "alerts"
    id = Column(Integer, primary_key=True)
    level = Column(String(16))
    title = Column(Text)
    reason = Column(Text)
    created_ist = Column(DateTime, default=datetime.utcnow)
    acknowledged = Column(Boolean, default=False)
