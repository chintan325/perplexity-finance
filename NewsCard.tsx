export function NewsCard({n}:{n:any}){
  return (
    <div className="card">
      <a className="font-medium" href={n.url} target="_blank" rel="noreferrer">{n.headline}</a>
      <div className="text-sm opacity-70">{n.source} • {n.published_ist}</div>
      {n.why_it_matters && <div className="text-sm mt-1">{n.why_it_matters}</div>}
      <div className="text-xs mt-2 flex flex-wrap gap-2">
        <span className="badge">Sentiment: {n.sentiment}</span>
        <span className="badge">Impact: {n.impact_window}</span>
        <span className="badge">Conf: {n.confidence}</span>
      </div>
    </div>
  );
}
