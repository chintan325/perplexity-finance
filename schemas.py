from pydantic import BaseModel, AnyHttpUrl, Field
from typing import List, Literal

Sentiment = Literal["bullish", "bearish", "neutral"]
Impact = Literal["intraday", "1-5d", "1-4w"]

class NewsItem(BaseModel):
    headline: str
    source: str
    url: AnyHttpUrl
    published_ist: str
    tickers: List[str] = []
    sectors: List[str] = []
    geo: List[str] = []
    sentiment: Sentiment
    impact_window: Impact
    confidence: float = Field(ge=0, le=1)
    why_it_matters: str
    quoted_fact: str

class MacroEvent(BaseModel):
    event: str
    period_or_meeting: str
    actual: str
    consensus: str
    prior: str
    deviation_vs_consensus: str
    released_ist: str
    instant_take: str
    likely_market_effect: str
    confidence: float
    source: str
    url: AnyHttpUrl

class FlowsFXRates(BaseModel):
    fii_dii: dict
    fx: dict
    rates: dict
    vol: dict

class AICalls(BaseModel):
    daily_brief: str
    risk_radar: str
    playbook: list

class Panels(BaseModel):
    global_news: List[NewsItem]
    india_news: List[NewsItem]
    macro_events: List[MacroEvent]
    flows_fx_rates: FlowsFXRates
    watchlist_news: List[NewsItem]
    ai_calls: AICalls

class PanelsEnvelope(BaseModel):
    as_of_ist: str
    panels: Panels
