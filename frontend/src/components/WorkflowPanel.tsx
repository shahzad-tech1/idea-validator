import { FormEvent, useEffect, useRef, useState } from "react";
import { Profile } from "../client";
import { apiUrl, authHeaders } from "../api";
import { LiveProgress } from "./LiveProgress";
import { PendingAction, PendingRun } from "./PendingAction";
import { ProgressEvent, parseSsePayload } from "../sse";
import { VerdictCard } from "./VerdictCard";
import { VerdictState } from "../verdict";

export type VerdictOutput = {
  verdict: VerdictState; stability: "STABLE" | "BORDERLINE";
  score: number; confidence: number; gates: Record<string, "pass" | "fail">;
  sensitivity?: { runs: number };
  scores: { dimension: string; score: number; evidence_ids?: string[] }[];
  hard_gate_results?: { gate: string; passed: boolean; reason?: string | null }[];
  what_would_make_go?: { dimension: string; new_score: number; change: string }[];
};
export type EvidenceItem = {
  evidence_id: string; card_id?: string; url: string; source: string; quote: string; retrieved_at?: string;
};
type WorkflowResult = {
  ideas: { title: string; summary: string; verdict: VerdictOutput }[];
  evidence: EvidenceItem[]; limitations: string[];
  niches?: { niche_id: string; name: string; trend: string; trend_basis: string; evidence_ids: string[] }[];
  debate?: { rounds: number; claims: number; accepted: number; rejected: number;
    defeated: { candidate_id: string; reason: string }[];
    candidates?: { candidate_id: string; title: string }[] } | null;
};
type RunResponse = {
  run_id: string; status: string; profile_version: number; cache_hit?: boolean;
  result?: WorkflowResult | null; error?: string | null; pending?: PendingRun | null;
};
const PAUSED = ["awaiting_approval", "awaiting_input"];

export function WorkflowPanel({ token, profile, openHistory }: { token: string; profile: Profile; openHistory?: () => void }) {
  const [kind, setKind] = useState<"discover" | "validate">("discover");
  const [inputs, setInputs] = useState({ discover: "", validate: "" });
  const idea = inputs[kind];
  const [events, setEvents] = useState<ProgressEvent[]>([]);
  const [error, setError] = useState("");
  const [streamWarning, setStreamWarning] = useState("");
  const [active, setActive] = useState(false);
  const [status, setStatus] = useState("");
  const [result, setResult] = useState<WorkflowResult | null>(null);
  const [cacheHit, setCacheHit] = useState(false);
  const operation = useRef<AbortController | null>(null);
  const activeRun = useRef<string | null>(null);
  const [pending, setPending] = useState<PendingRun | null>(null);
  const [actionBusy, setActionBusy] = useState(false);

  useEffect(() => {
    setActive(false); setEvents([]); setResult(null); setStatus(""); setError(""); setStreamWarning(""); setPending(null);
    return () => { operation.current?.abort(); operation.current = null; };
  }, [token, profile.user_id, profile.profile_version]);

  async function start(event: FormEvent) {
    event.preventDefault();
    if (operation.current || !idea.trim()) return;
    const controller = new AbortController();
    const streamController = new AbortController();
    operation.current = controller;
    const current = () => operation.current === controller && !controller.signal.aborted;
    const stopStream = () => streamController.abort();
    controller.signal.addEventListener("abort", stopStream, { once: true });
    setActive(true); setError(""); setStreamWarning(""); setEvents([]);
    setResult(null); setStatus("queued"); setCacheHit(false); setPending(null);
    const fail = (message: string) => {
      if (current()) { setError(message); setStatus("failed"); setActive(false); }
      controller.abort();
    };
    // The run timeout pauses while the server waits for the user's approval or answer.
    let timeout: number | undefined;
    const armTimeout = () => {
      if (timeout === undefined) timeout = window.setTimeout(() => fail("The run timed out. Please try again."), 180_000);
    };
    const disarmTimeout = () => { window.clearTimeout(timeout); timeout = undefined; };
    armTimeout();

    async function request(path: string, init: RequestInit = {}, signal = controller.signal) {
      const response = await fetch(apiUrl(path), {
        ...init, signal, headers: { "Content-Type": "application/json", ...authHeaders(token) },
      });
      if (!response.ok) {
        const body = await response.json().catch(() => ({}));
        const message = response.status === 409
          ? "Your profile changed. Refresh your profile before starting another run."
          : response.status === 401 ? "Your session expired. Please sign in again."
          : body.detail?.message ?? body.detail ?? `Request failed (${response.status})`;
        if ([401, 403, 409].includes(response.status)) fail(String(message));
        throw new Error(String(message));
      }
      return response;
    }

    async function stream(runId: string) {
      let reader: ReadableStreamDefaultReader<Uint8Array> | undefined;
      const cancelReader = () => { void reader?.cancel().catch(() => undefined); };
      try {
        const response = await request(`/runs/${encodeURIComponent(runId)}/events`, {}, streamController.signal);
        if (!response.body) throw new Error("Progress streaming is unavailable");
        reader = response.body.getReader();
        streamController.signal.addEventListener("abort", cancelReader, { once: true });
        if (streamController.signal.aborted) cancelReader();
        const decoder = new TextDecoder();
        let pending = "";
        const append = (block: string) => {
          const parsed = parseSsePayload(block).filter((item) =>
            item.run_id === runId && typeof item.cost_usd === "number" && typeof item.step_id === "number",
          );
          if (current() && !streamController.signal.aborted && parsed.length) setEvents((previous) => [...previous, ...parsed]);
        };
        while (!streamController.signal.aborted) {
          const { value, done } = await reader.read();
          pending = (pending + decoder.decode(value, { stream: !done })).replace(/\r\n/g, "\n");
          let boundary: number;
          while ((boundary = pending.indexOf("\n\n")) >= 0) {
            append(pending.slice(0, boundary)); pending = pending.slice(boundary + 2);
          }
          if (pending.length > 1_000_000) throw new Error("Progress event exceeds the supported size");
          if (done) { if (pending.trim()) append(pending); break; }
        }
      } catch {
        if (current() && !streamController.signal.aborted) setStreamWarning("Live progress is unavailable. Checking run status continues.");
      } finally {
        streamController.signal.removeEventListener("abort", cancelReader);
        if (reader) { await reader.cancel().catch(() => undefined); reader.releaseLock(); }
      }
    }

    try {
      const response = await request(`/${kind}`, {
        method: "POST",
        body: JSON.stringify({ profile, ...(kind === "validate" ? { idea: idea.trim() } : { niche_wish: idea.trim() }) }),
      });
      let run = await response.json() as RunResponse;
      if (!current()) return;
      if (!run.run_id) throw new Error("The server did not return a run ID");
      const runId = run.run_id;
      activeRun.current = runId;
      void stream(runId);
      while (current()) {
        if (run.profile_version !== profile.profile_version) throw new Error("Your profile changed. Refresh your profile before starting another run.");
        setStatus(run.status);
        if (run.status === "declined") {
          setPending(null);
          setActive(false);
          return;
        }
        if (run.status === "failed") throw new Error(run.error || "The workflow did not complete. Please try again.");
        if (run.status === "completed") {
          if (!run.result) throw new Error("The completed run did not include results");
          setResult(run.result); setCacheHit(run.cache_hit ?? false); break;
        }
        if (!["queued", "running", ...PAUSED].includes(run.status)) throw new Error("The server returned an unsupported run status");
        if (PAUSED.includes(run.status)) { disarmTimeout(); setPending(run.pending ?? null); }
        else { armTimeout(); setPending(null); }
        await new Promise<void>((resolve) => {
          const finish = () => { window.clearTimeout(timer); controller.signal.removeEventListener("abort", finish); resolve(); };
          const timer = window.setTimeout(finish, 500);
          controller.signal.addEventListener("abort", finish, { once: true });
        });
        if (!current()) break;
        const polled = await request(`/runs/${encodeURIComponent(runId)}`);
        run = await polled.json() as RunResponse;
        if (run.run_id !== runId) throw new Error("The server returned a different run");
      }
    } catch (reason) {
      if (current()) { setError(reason instanceof Error ? reason.message : "Unable to run workflow"); setStatus("failed"); }
    } finally {
      disarmTimeout(); streamController.abort(); setPending(null); activeRun.current = null;
      controller.signal.removeEventListener("abort", stopStream);
      if (operation.current === controller) { operation.current = null; setActive(false); }
    }
  }

  async function act(path: "approve" | "answer", body: object) {
    const runId = activeRun.current;
    if (!runId || actionBusy) return;
    setActionBusy(true); setError("");
    try {
      const response = await fetch(apiUrl(`/runs/${encodeURIComponent(runId)}/${path}`), {
        method: "POST", body: JSON.stringify(body),
        headers: { "Content-Type": "application/json", ...authHeaders(token) },
      });
      if (!response.ok) {
        const detail = await response.json().catch(() => ({}));
        throw new Error(String(detail.detail?.message ?? `Request failed (${response.status})`));
      }
      setPending(null);
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Unable to send your response");
    } finally {
      setActionBusy(false);
    }
  }

  const evidence = Object.fromEntries((result?.evidence ?? [])
    .filter((item) => /^https?:\/\//i.test(item.url))
    .map((item) => [item.evidence_id, { url: item.url, label: item.source || item.evidence_id }]));

  function switchKind(next: "discover" | "validate") {
    if (next === kind) return;
    setKind(next); setResult(null); setEvents([]); setStatus(""); setError(""); setStreamWarning(""); setCacheHit(false);
  }

  return <section className="card workflow-card">
    <div className="tabs">
      <button disabled={active} aria-pressed={kind === "discover"} className={kind === "discover" ? "tab-active" : ""} onClick={() => switchKind("discover")}>Discover</button>
      <button disabled={active} aria-pressed={kind === "validate"} className={kind === "validate" ? "tab-active" : ""} onClick={() => switchKind("validate")}>Validate</button>
    </div>
    <div className="workflow-intro">
      <h2>{kind === "discover" ? "Find your next opportunity." : "Put your idea to the test."}</h2>
      <p>{kind === "discover" ? "Choose a niche. Explore source-linked research and the opportunities it supports." : "Describe your idea and who it helps. Inspect the evidence behind every assessment."}</p>
    </div>
    <form onSubmit={start} aria-busy={active}>
      <label>{kind === "discover" ? "What niche should we explore?" : "What idea should we validate?"}
        <textarea required disabled={active} value={idea} onChange={(event) => setInputs(previous => ({ ...previous, [kind]: event.target.value }))} placeholder="Describe the question in one sentence" />
      </label>
      <button type="submit" disabled={active || !idea.trim()}>{active ? "Running…" : `Start ${kind}`}</button>
    </form>
    {status && <p role="status">Run status: {status}</p>}
    {error && <p className="error" role="alert">{error}</p>}
    {streamWarning && <p role="status">{streamWarning}</p>}
    {pending && <PendingAction pending={pending} busy={actionBusy}
      onDecision={(decision) => void act("approve", { decision })}
      onAnswer={(answer) => void act("answer", { answer })} />}
    <LiveProgress events={events} />
    {result && <section aria-label="Workflow results">
      {result.ideas.length > 0 && openHistory && <button onClick={openHistory}>View saved ideas</button>}
      {result.ideas.length === 0 && <p>No ideas were returned for this run.</p>}
      {result.ideas.map((item, index) => <section key={index}>
        <h2>{item.title}</h2><p>{item.summary}</p>
        <VerdictCard {...item.verdict} evidence={evidence} cacheHit={cacheHit}
          missingData={item.verdict.hard_gate_results?.filter((gate) => !gate.passed && gate.gate === "evidence").map((gate) => gate.reason || gate.gate)} />
      </section>)}
      {result.niches && result.niches.length > 0 && <section aria-label="Niches"><h3>Niches and trends</h3><ul>
        {result.niches.map((niche) => <li key={niche.niche_id}>{niche.name} — <strong>{niche.trend}</strong>
          <small className="muted"> ({niche.evidence_ids.length} sources; {niche.trend_basis})</small></li>)}
      </ul></section>}
      {result.debate && <section aria-label="Debate"><h3>Debate</h3>
        <p>{result.debate.rounds} round(s): {result.debate.accepted} of {result.debate.claims} claims accepted by the critic.</p>
        {result.debate.defeated.length > 0 && <ul>{result.debate.defeated.map((item) => <li key={item.candidate_id}>
          Eliminated: {result.debate?.candidates?.find((c) => c.candidate_id === item.candidate_id)?.title ?? item.candidate_id} — {item.reason}
        </li>)}</ul>}
      </section>}
      {result.evidence.length > 0 && <section aria-label="Evidence"><h3>Evidence · {result.evidence.length} sources</h3>
        {result.evidence.map((item, index) => <details className="evidence-panel" key={item.evidence_id} open={index === 0}>
          <summary><span>{String(index + 1).padStart(2, "0")} · {item.source || item.evidence_id}</span></summary>
          <div><blockquote>{item.quote}</blockquote>
            {evidence[item.evidence_id] && <a className="evidence-link" aria-label={item.source || item.evidence_id} href={item.url} target="_blank" rel="noreferrer">Open original source ↗</a>}
          </div>
        </details>)}
      </section>}
      {result.limitations.length > 0 && <section aria-label="Limitations"><h3>Limitations</h3><ul>
        {result.limitations.map((limitation, index) => <li key={index}>{limitation}</li>)}
      </ul></section>}
    </section>}
  </section>;
}
