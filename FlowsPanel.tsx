export function FlowsPanel({flows}:{flows:any}){
  const f = flows?.fii_dii || {}; const fx = flows?.fx||{}; const rates=flows?.rates||{}; const vol=flows?.vol||{};
  return (
    <div className="card grid gap-1">
      <div className="hdr">Flows / FX / Rates / Vol</div>
      <div className="text-sm">FII Net: ₹{f.fii_net_cr ?? '—'} Cr · DII Net: ₹{f.dii_net_cr ?? '—'} Cr · {f.date_ist ?? ''}</div>
      <div className="text-xs opacity-70">Source: {f.source ?? ''}</div>
      <div className="text-sm">USD/INR: {fx.usd_inr ?? '—'} · DXY: {fx.dxy ?? '—'} · EUR/USD: {fx.eur_usd ?? '—'} · USD/JPY: {fx.usd_jpy ?? '—'}</div>
      <div className="text-sm">IN 10Y: {rates.india_10y ?? '—'}% · US 10Y: {rates.us_10y ?? '—'}%</div>
      <div className="text-sm">India VIX: {vol.india_vix ?? '—'} · VIX: {vol.vix ?? '—'}</div>
    </div>
  );
}
