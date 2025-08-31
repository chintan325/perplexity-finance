'use client';
import { useEffect, useState } from 'react';
import { fetchLatest } from '../lib/api';
import { usePanelsWS } from '../lib/useWS';
import { NewsCard } from '../components/NewsCard';
import { MacroTable } from '../components/MacroTable';
import { FlowsPanel } from '../components/FlowsPanel';
import { TickerTape } from '../components/TickerTape';

export default function Home(){
  const [data, setData] = useState<any>(null);
  async function refresh(){ setData(await fetchLatest()); }
  useEffect(()=>{ refresh(); },[]);
  usePanelsWS((payload)=> setData(payload));

  const tape = [
    `Global headlines: ${data?.panels?.global_news?.[0]?.headline ?? '…'}`,
    `India headlines: ${data?.panels?.india_news?.[0]?.headline ?? '…'}`,
    `FII: ₹${data?.panels?.flows_fx_rates?.fii_dii?.fii_net_cr ?? '—'} Cr`,
    `DII: ₹${data?.panels?.flows_fx_rates?.fii_dii?.dii_net_cr ?? '—'} Cr`,
  ];

  return (
    <main className="p-6 max-w-7xl mx-auto space-y-4">
      <header className="flex items-center justify-between">
        <h1 className="text-2xl font-bold tracking-tight">Perplexity Finance — Bloomberg‑lite</h1>
        <div className="text-xs opacity-70">as of {data?.as_of_ist ?? '—'} IST</div>
      </header>

      <TickerTape items={tape} />

      {!data && <p className="opacity-70">Loading…</p>}
      {data && (
        <section className="grid lg:grid-cols-2 gap-4">
          <div className="space-y-3">
            <div className="hdr">Global News</div>
            {data.panels.global_news.slice(0,10).map((n:any,i:number)=> <NewsCard key={i} n={n} />)}
          </div>
          <div className="space-y-3">
            <div className="hdr">India News</div>
            {data.panels.india_news.slice(0,10).map((n:any,i:number)=> <NewsCard key={i} n={n} />)}
          </div>
          <div className="lg:col-span-2">
            <MacroTable rows={data.panels.macro_events || []} />
          </div>
          <div className="lg:col-span-2">
            <FlowsPanel flows={data.panels.flows_fx_rates || {}} />
          </div>
        </section>
      )}
    </main>
  );
}
