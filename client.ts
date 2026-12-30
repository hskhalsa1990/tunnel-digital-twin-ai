export interface Reading { strain: number; alert: boolean; }

export async function latest(base = "http://localhost:3000"): Promise<Reading> {
  const res = await fetch(`${base}/api/latest`);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return (await res.json()) as Reading;
}
