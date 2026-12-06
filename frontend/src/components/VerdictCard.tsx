import { DIMENSIONS, verdictTone, VerdictState } from "../verdict";

type Score = { dimension: string; score: number; evidence_ids?: string[] };
type Props = { verdict: VerdictState; stability: "STABLE" | "BORDERLINE"; sensitivity?: { runs: number }; score: number; confidence: number; gates: Record<string, "pass" | "fail">; hard_gate_results?: { gate: string; passed: boolean; reason?: string | null }[]; scores: Score[]; evidence?: Record<string, { url: string; label: string }>; cacheHit?: boolean; missingData?: string[] };

export function VerdictCard({ verdict, stability, sensitivity, score, confidence, gates, hard_gate_results = [], scores, evidence = {}, cacheHit = false, missingData = [] }: Props) {
  const insufficient = verdict === "INSUFFICIENT EVIDENCE";
  const assessed = !insufficient && typeof sensitivity?.runs === "number" && Number.isFinite(sensitivity.runs) && sensitivity.runs > 0;
  return <article className="verdict-card">
    <div className="verdict-heading"><div><p className="eyebrow">Decision</p><h2 className={`verdict-${verdictTone(verdict)}`}>{verdict}</h2></div>{cacheHit && <span className="badge">Cache hit</span>}</div>
    {insufficient && <p className="callout">There is not enough qualifying evidence for a supported decision. Retrieved sources may not qualify as decision evidence. Missing evidence: {missingData.length ? missingData.join(", ") : "the evidence set is incomplete."}</p>}
    <div className="verdict-summary"><span>Score <strong>{insufficient && confidence === 0 ? "Not assessed" : `${score.toFixed(1)}/100`}</strong></span><span>Confidence <strong>{Math.round(confidence * 100)}%</strong><meter className="confidence-meter" min={0} max={1} value={confidence} aria-label="Decision confidence" /></span><span>Stability <strong>{assessed ? stability : "Not assessed"}</strong></span></div>
    {insufficient && <p>Scores are provisional and do not establish the idea's quality. Stability does not indicate evidence quality or confidence.</p>}
    {assessed && stability === "BORDERLINE" && <p className="callout caution">BORDERLINE: small changes in evidence may flip this decision.</p>}
    <h3>Hard gates</h3><div className="gate-grid">{Object.entries(gates).map(([name, result]) => <span key={name} className={result === "pass" ? "gate-pass" : "gate-fail"}>{name}: {result}</span>)}</div>
    {hard_gate_results.filter(gate => !gate.passed && gate.reason && gate.gate.toLowerCase() !== "evidence").map(gate => <p key={gate.gate}>{gate.gate}: {gate.reason}</p>)}
    <h3>Six dimensions{insufficient ? " (provisional)" : ""}</h3>
    <div className="score-list">{DIMENSIONS.map((dimension) => {
      const item = scores.find((scoreItem) => scoreItem.dimension === dimension);
      return <div className="score-row" key={dimension}>
        <span>{dimension.replace("_", " ")}</span>
        <strong>{item ? `${item.score.toFixed(1)}/5` : "—"}
          {item && <span className="score-indicator" aria-hidden="true"><span style={{ width: `${Math.max(0, Math.min(100, item.score * 20))}%` }} /></span>}
        </strong>
        <span>{item?.evidence_ids?.map((id) => evidence[id] ? <a href={evidence[id].url} key={id}>{evidence[id].label}</a> : null)}</span>
      </div>;
    })}</div>
  </article>;
}
