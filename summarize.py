import os, json, zoneinfo
from datetime import datetime
from openai import OpenAI
IST = zoneinfo.ZoneInfo("Asia/Kolkata")
from ..schemas import PanelsEnvelope
from .prompts import MASTER_PROMPT

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def build_payload(global_items, india_items, macro_events, flows, watchlist_items):
    return {
        "as_of_ist": datetime.now(IST).strftime("%Y-%m-%d %H:%M"),
        "panels": {
            "global_news": global_items,
            "india_news": india_items,
            "macro_events": macro_events,
            "flows_fx_rates": flows,
            "watchlist_news": watchlist_items,
            "ai_calls": {"daily_brief": "", "risk_radar": "", "playbook": []}
        }
    }

def call_llm(envelope):
    messages=[
        {"role":"system","content":MASTER_PROMPT},
        {"role":"user","content":"Return STRICT JSON only for panels. Here is input to refine and complete: \n"+json.dumps(envelope)}
    ]
    r = client.chat.completions.create(model="gpt-5", messages=messages, temperature=0.2)
    content = r.choices[0].message.content
    try:
        parsed = json.loads(content)
        _ = PanelsEnvelope(**parsed)  # validate
        return content
    except Exception:
        return json.dumps(envelope)
