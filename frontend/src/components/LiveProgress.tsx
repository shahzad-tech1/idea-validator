import { ProgressEvent } from "../sse";

export function LiveProgress({ events, costLimit = 1 }: { events: ProgressEvent[]; costLimit?: number }) {
  const spend = events.reduce((total, event) => total + event.cost_usd, 0);
  const overBudget = spend >= costLimit;
  return <section className="progress-panel"><div className="progress-header"><div><p className="eyebrow">Live run</p><h2>Agent activity</h2></div><strong className={overBudget ? "warning" : ""}>${spend.toFixed(2)} spent</strong></div>{events.length === 0 ? <p className="muted">Waiting for the first agent event…</p> : <ol className="timeline">{events.map((event, index) => <li key={`${event.run_id}-${event.step_id}-${index}`}><span className="timeline-dot" /><div><strong>{event.agent}</strong><span className="event-meta"> · {event.status} · {event.event}</span><p>{event.message}</p><small>${event.cost_usd.toFixed(4)} · step {event.step_id}</small></div></li>)}</ol>}{overBudget && <div className="budget-card"><strong>Deep research needs approval</strong><p className="muted">The next step may exceed your budget. Approve it only if the expected evidence is worth the spend.</p><button>Approve deep search</button><button className="secondary">Decline</button></div>}</section>;
}
