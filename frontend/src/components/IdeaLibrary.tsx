import { FormEvent, useEffect, useState } from "react";
import { ApiClient } from "../client";
import { DIMENSIONS } from "../verdict";
import { LoadingState } from "./Icon";
import { ComparisonView } from "./ComparisonView";
import { VerdictCard } from "./VerdictCard";
import type { EvidenceItem, VerdictOutput } from "./WorkflowPanel";

type Idea = { idea_id: string; title: string; summary: string; version: number; label: string | null };
type Revision = {
  version: number; kind: string; verdict: VerdictOutput | null; label: string | null;
  change: { dimension: string; claim?: string; evidence_ids?: string[]; new_score?: number } | null;
};
type History = { versions: Revision[]; evidence: EvidenceItem[]; limitations: string[] };
type Comparison = { ideas: { id: string; title: string; version: number; scores: Record<string, number> }[] };

function useRead<T>(token: string, path: string, refresh: number) {
  const [result, setResult] = useState<{ data?: T; error?: string }>({});
  useEffect(() => {
    const controller = new AbortController();
    setResult({});
    if (path) new ApiClient(token).request<T>(path, { signal: controller.signal })
      .then(data => { if (!controller.signal.aborted) setResult({ data }); })
      .catch(reason => { if (!controller.signal.aborted) setResult({ error: reason.message }); });
    return () => controller.abort();
  }, [token, path, refresh]);
  return result;
}

export function IdeaLibrary({ token }: { token: string }) {
  const [refresh, setRefresh] = useState(0);
  const [open, setOpen] = useState("");
  const [selected, setSelected] = useState<string[]>([]);
  const list = useRead<{ items: Idea[] }>(token, "/ideas", refresh);
  const comparison = useRead<Comparison>(token,
    selected.length >= 2 ? "/compare?idea_ids=" + selected.map(encodeURIComponent).join(",") : "", refresh);
  const reload = () => setRefresh(value => value + 1);
  return <>
    <section className="card"><h2>Saved ideas</h2>
      <button onClick={reload}>Refresh history</button>
      {list.error && <p role="alert">{list.error}</p>}
      {!list.error && !list.data && <LoadingState label="Loading ideas…" />}
      {list.data?.items.length === 0 && <p>No saved ideas yet.</p>}
      {!!list.data?.items.length && <p>Select two or more ideas to compare their latest versions.</p>}
      <ul className="idea-list">{list.data?.items.map(idea => <li key={idea.idea_id}>
        <label><input type="checkbox" aria-label={`Compare ${idea.title}`} checked={selected.includes(idea.idea_id)}
          onChange={e => setSelected(e.target.checked ? [...selected, idea.idea_id] : selected.filter(id => id !== idea.idea_id))} /></label>
        <div><button className="link-button" onClick={() => setOpen(idea.idea_id)}>{idea.title}</button>
          <small>v{idea.version} · {idea.label}</small><p>{idea.summary}</p></div>
      </li>)}</ul>
    </section>
    {selected.length >= 2 && (comparison.error ? <p role="alert">{comparison.error}</p> :
      comparison.data ? <ComparisonView ideas={comparison.data.ideas} /> : <p role="status">Loading comparison…</p>)}
    {open && <VersionHistory key={open} token={token} id={open} refresh={refresh} reload={reload} />}
  </>;
}

function VersionHistory({ token, id, refresh, reload }: { token: string; id: string; refresh: number; reload: () => void }) {
  const { data, error } = useRead<History>(token, `/ideas/${encodeURIComponent(id)}/versions`, refresh);
  const [chosen, setChosen] = useState<number | null>(null);
  if (error) return <p role="alert">{error}</p>;
  if (!data) return <p role="status">Loading versions…</p>;
  const latest = data.versions.reduce<Revision | undefined>((current, item) =>
    !current || item.version > current.version ? item : current, undefined);
  const revision = data.versions.find(item => item.version === chosen) ?? latest;
  if (!revision || !latest) return <p>No versions available.</p>;
  const { verdict, change } = revision;
  const links = Object.fromEntries(data.evidence.filter(e => /^https?:\/\//i.test(e.url))
    .map(e => [e.evidence_id, { url: e.url, label: e.source }]));
  return <section className="card"><h2>Version history</h2>
    <label>Saved version<select value={revision.version} onChange={e => setChosen(Number(e.target.value))}>
      {data.versions.map(v => <option key={v.version} value={v.version}>v{v.version} · {v.kind}</option>)}
    </select></label>
    {change?.claim && <p>Challenge to {change.dimension} — {change.claim} ({change.evidence_ids?.join(", ")})</p>}
    {change?.new_score !== undefined && <p>Hypothetical {change.dimension} score · {change.new_score}/5</p>}
    {verdict ? <VerdictCard {...verdict} evidence={links}
      missingData={verdict.hard_gate_results?.filter(g => !g.passed).map(g => g.reason || g.gate)} /> :
      <p>{revision.label} · Detailed scores unavailable for this version.</p>}
    {data.limitations.map(text => <p key={text}>{text}</p>)}
    {data.evidence.map(e => <blockquote key={e.evidence_id}>{e.quote} {links[e.evidence_id] &&
      <a href={e.url}>{e.source}</a>}</blockquote>)}
    {verdict && revision.version === latest.version && <RevisionForm key={latest.version} token={token} id={id}
      version={latest.version} verdict={verdict} evidence={data.evidence} onSaved={() => { setChosen(null); reload(); }} />}
  </section>;
}

function RevisionForm({ token, id, version, verdict, evidence, onSaved }: {
  token: string; id: string; version: number; verdict: VerdictOutput; evidence: EvidenceItem[]; onSaved: () => void;
}) {
  const [kind, setKind] = useState<"challenge" | "whatif">("whatif");
  const [dimension, setDimension] = useState<string>(DIMENSIONS[0]);
  const [score, setScore] = useState("");
  const [claim, setClaim] = useState("");
  const [citation, setCitation] = useState(evidence[0]?.evidence_id ?? "");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  async function save(event: FormEvent) {
    event.preventDefault();
    if (busy) return;
    setBusy(true); setError("");
    try {
      const change = kind === "whatif" ? { new_score: Number(score) } : { claim: claim.trim(), evidence_ids: [citation] };
      await new ApiClient(token).request(`/ideas/${encodeURIComponent(id)}/${kind}`, {
        method: "POST", body: JSON.stringify({ base_version: version, dimension, ...change }),
      });
      onSaved();
    } catch (reason) { setError(reason instanceof Error ? reason.message : "Could not save version."); }
    finally { setBusy(false); }
  }
  return <form onSubmit={save}><fieldset disabled={busy}><legend>Create a version from v{version}</legend>
    <label>Change type<select value={kind} onChange={e => { setKind(e.target.value === "whatif" ? "whatif" : "challenge"); setError(""); }}>
      <option value="whatif">What-If</option><option value="challenge">Challenge</option>
    </select></label>
    <label>Dimension<select value={dimension} onChange={e => setDimension(e.target.value)}>
      {DIMENSIONS.map(d => <option key={d} value={d}>{d.replace("_", " ")}</option>)}</select></label>
    {kind === "whatif" ? <>
      {verdict.what_would_make_go?.map(s => <button key={s.dimension} type="button"
        onClick={() => { setDimension(s.dimension); setScore(String(s.new_score)); }}>{s.change}</button>)}
      <label>Hypothetical score (0–5)<input type="number" min="0" max="5" step="any" required value={score}
        onChange={e => setScore(e.target.value)} /></label>
    </> : <>
      <p>Enter an exact excerpt from the selected supporting evidence.</p>
      <label>Objection<textarea required maxLength={2000} value={claim} onChange={e => setClaim(e.target.value)} /></label>
      {evidence.length ? <label>Supporting evidence<select value={citation} onChange={e => setCitation(e.target.value)}>
        {evidence.map(e => <option key={e.evidence_id} value={e.evidence_id}>{e.source} — {e.quote}</option>)}</select></label>
        : <p>This idea has no saved evidence to cite.</p>}
      {evidence.length > 0 && <button type="button" onClick={() => setClaim((evidence.find(e => e.evidence_id === citation)?.quote ?? "").trim().slice(0, 2000))}>Use selected evidence excerpt</button>}
    </>}
    {error && <p role="alert">{error}</p>}
    <button disabled={busy || (kind === "challenge" && (!citation || !claim.trim()))}>Save {kind === "whatif" ? "What-If" : "Challenge"} version</button>
  </fieldset></form>;
}
