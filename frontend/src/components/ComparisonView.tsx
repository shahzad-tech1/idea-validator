import { DIMENSIONS } from "../verdict";

export function ComparisonView({ ideas }: { ideas: Array<{ id: string; title: string; version?: number; scores: Record<string, number> }> }) {
  if (!ideas.length) return <section className="card"><p className="eyebrow">History · Compare</p><h2>No saved ideas yet.</h2><p className="muted">Completed Discover and Validate runs will appear here for six-dimension comparison.</p></section>;
  return <section className="card"><p className="eyebrow">History · Compare</p><h2>Compare ideas</h2><div className="comparison-table"><table><thead><tr><th scope="col">Dimension</th>{ideas.map((idea) => <th scope="col" key={idea.id}>{idea.title}{idea.version !== undefined && ` (v${idea.version})`}</th>)}</tr></thead><tbody>{DIMENSIONS.map((dimension) => <tr key={dimension}><th scope="row">{dimension.replace("_", " ")}</th>{ideas.map((idea) => <td key={idea.id}>{idea.scores[dimension] === undefined ? "—" : `${idea.scores[dimension].toFixed(1)}/5`}</td>)}</tr>)}</tbody></table></div></section>;
}
