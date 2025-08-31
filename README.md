# Perplexity Finance — Bloomberg‑lite (Global + India, Realtime, AI‑Augmented)

## Quick start
1) Copy `.env.example` → `.env` and set keys (at least `OPENAI_API_KEY`).
2) Build & run:
```bash
docker compose up --build
```
3) Open http://localhost → dashboard.
4) Manually trigger a refresh (optional):
```bash
docker compose exec worker celery -A app.tasks call app.tasks.refresh_panels
```

### Notes
- Sources: CNBC/Reuters/Moneycontrol/LiveMint/Business Standard RSS (no paywalled copy). 
- Macro calendars: RBI/MOSPI/US BLS scaffolds (safe placeholders if layout drifts).
- India FII/DII flows: NSE first, safe fallback placeholder.
- AI model: `gpt-5` (change in `backend/app/ai/summarize.py` if needed).
- Theme: Bloomberg‑lite dark; ticker tape at top; responsive cards & tables.
