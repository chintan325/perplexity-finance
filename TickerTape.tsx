export function TickerTape({items}:{items:string[]}){
  return (
    <div className="w-full overflow-hidden border border-white/10 rounded-xl bg-black/30">
      <div className="whitespace-nowrap animate-[scroll_30s_linear_infinite] py-2 px-4 text-sm">
        {items.map((t,i)=>(<span key={i} className="mr-8">{t}</span>))}
      </div>
      <style jsx>{`
        @keyframes scroll { from { transform: translateX(0); } to { transform: translateX(-50%); } }
      `}</style>
    </div>
  );
}
