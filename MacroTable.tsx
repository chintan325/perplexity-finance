export function MacroTable({rows}:{rows:any[]}){
  return (
    <div className="card">
      <div className="hdr mb-2">Macro Events</div>
      <div className="overflow-x-auto">
        <table className="w-full text-sm">
          <thead className="text-left text-gray-400">
            <tr>
              <th>Event</th><th>Period</th><th>Actual</th><th>Consensus</th><th>Prior</th><th>Deviation</th><th>Released (IST)</th>
            </tr>
          </thead>
          <tbody>
            {rows?.slice(0,20).map((r:any,i:number)=> (
              <tr key={i} className="border-t border-white/5">
                <td className="py-2"><a href={r.url} target="_blank" className="underline">{r.event}</a></td>
                <td>{r.period_or_meeting}</td><td>{r.actual}</td><td>{r.consensus}</td><td>{r.prior}</td><td>{r.deviation_vs_consensus}</td><td>{r.released_ist}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
