import { DIMENSIONS } from "../verdict";

export function ComparisonView({ ideas }: { ideas: Array<{ id: string; title: string; scores: Record<string, number> }> }) {
  if (!ideas.length) return <section className="card"><p className="eyebrow">History · Compare</p><h2>No saved ideas yet.</h2><p className="muted">Completed Discover and Validate runs will appear here for six-dimension comparison.</p></section>;
  return <section className="card"><p className="eyebrow">History · Compare</p><h2>Compare ideas</h2><div className="comparison-table"><div className="comparison-row comparison-head"><span>Dimension</span>{ideas.map((idea) => <strong key={idea.id}>{idea.title}</strong>)}</div>{DIMENSIONS.map((dimension) => <div className="comparison-row" key={dimension}><span>{dimension.replace("_", " ")}</span>{ideas.map((idea) => <span key={idea.id}>{idea.scores[dimension]?.toFixed(1) ?? "—"}/5</span>)}</div>)}</div></section>;
}
