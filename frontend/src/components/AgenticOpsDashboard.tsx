import { useEffect, useState } from "react";
import { ApiClient } from "../client";

type DashboardData = {
  runs: { total: number; events: number };
  spend_usd: { total: number; average_per_run: number };
  latency_ms: { average: number; max: number };
  cache_hit_rate: number;
  evaluation: { cases: number; passed: number; pass_rate: number };
  drift: { metrics?: Record<string, { absolute_delta: number }> };
  recent_runs: string[];
};

export function AgenticOpsDashboard({ token }: { token: string }) {
  const [data, setData] = useState<DashboardData | null>(null);
  const [error, setError] = useState("");
  useEffect(() => {
    new ApiClient(token).request<DashboardData>("/ops/dashboard")
      .then(setData)
      .catch((reason: unknown) => setError(reason instanceof Error ? reason.message : "Unable to load dashboard"));
  }, [token]);
  if (error) return <section className="card"><p className="error">{error}</p></section>;
  if (!data) return <section className="card"><p className="muted">Loading AgenticOps dashboard…</p></section>;
  return <section className="card ops-dashboard">
    <p className="eyebrow">AgenticOps</p><h2>Operational dashboard</h2>
    <div className="metric-grid">
      <div><strong>{data.runs.total}</strong><span>runs</span></div>
      <div><strong>${data.spend_usd.total.toFixed(2)}</strong><span>spend</span></div>
      <div><strong>{data.latency_ms.max > 0 ? `${data.latency_ms.average.toFixed(0)}ms` : "Not measured"}</strong><span>average latency</span></div>
      <div><strong>{(data.cache_hit_rate * 100).toFixed(0)}%</strong><span>cache hit rate</span></div>
      <div><strong>{data.evaluation.cases > 0 ? `${(data.evaluation.pass_rate * 100).toFixed(0)}%` : "Not run"}</strong><span>eval pass rate</span></div>
      <div><strong>{Object.keys(data.drift.metrics ?? {}).length}</strong><span>drift metrics</span></div>
    </div>
    <h3>Recent runs</h3>
    {data.recent_runs.length === 0 ? <p className="muted">No recorded runs yet.</p> : <ul>{data.recent_runs.map((run) => <li key={run}>{run}</li>)}</ul>}
  </section>;
}
