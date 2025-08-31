def to_news_item(raw, sentiment="neutral"):
    return {
        "headline": raw["title"],
        "source": raw["source"],
        "url": raw["url"],
        "published_ist": raw["published_ist"].strftime("%Y-%m-%d %H:%M"),
        "tickers": [], "sectors": [], "geo": [],
        "sentiment": sentiment, "impact_window": "intraday", "confidence": 0.5,
        "why_it_matters": "", "quoted_fact": raw["title"]
    }
