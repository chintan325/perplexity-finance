import { useEffect } from "react";
export function usePanelsWS(onUpdate:(payload:any)=>void){
  useEffect(()=>{
    const base = (process.env.NEXT_PUBLIC_WS_BASE || location.origin.replace("http","ws")) + "/ws";
    const ws = new WebSocket(base);
    ws.onmessage = (e)=>{
      try{
        const m = JSON.parse(e.data);
        if(m.type==='panels' && m.payload){ onUpdate(JSON.parse(m.payload)); }
      }catch{}
    };
    return ()=>ws.close();
  },[onUpdate]);
}
