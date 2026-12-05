export type ProgressEvent = { event: string; run_id: string; step_id: number; agent: string; status: string; cost_usd: number; message: string };

export function parseSseBlock(block: string): ProgressEvent | null {
  const data = block.split("\n").find((line) => line.startsWith("data: "))?.slice(6);
  if (!data) return null;
  try { return JSON.parse(data) as ProgressEvent; } catch { return null; }
}

export function parseSsePayload(payload: string): ProgressEvent[] {
  return payload.split("\n\n").map(parseSseBlock).filter((event): event is ProgressEvent => event !== null);
}
