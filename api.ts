export async function fetchLatest() {
  const base = process.env.NEXT_PUBLIC_API_BASE || "http://localhost";
  const r = await fetch(base + "/panels/latest", { cache: "no-store" });
  const t = await r.text();
  try { return JSON.parse(t); } catch { return null; }
}
