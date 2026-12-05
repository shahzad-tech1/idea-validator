import { FormEvent, useState } from "react";
import { ApiClient } from "../client";
import { apiUrl, authHeaders } from "../api";
import { LiveProgress } from "./LiveProgress";
import { ProgressEvent, parseSsePayload } from "../sse";

export function WorkflowPanel({ token }: { token: string }) {
  const [kind, setKind] = useState<"discover" | "validate">("discover"); const [idea, setIdea] = useState(""); const [events, setEvents] = useState<ProgressEvent[]>([]); const [error, setError] = useState("");
  async function start(event: FormEvent) { event.preventDefault(); setError(""); try { const run = await new ApiClient(token).request<{ run_id: string }>(`/${kind}`, { method: "POST", body: JSON.stringify({ profile: { user_id: "current", hours_per_week: 0, weeks_available: 0, team_size: 1, profile_version: 1 }, niche_wish: idea || null }) }); const response = await fetch(apiUrl(`/runs/${run.run_id}/events`), { headers: authHeaders(token) }); setEvents(parseSsePayload(await response.text())); } catch (reason) { setError(reason instanceof Error ? reason.message : "Unable to start run"); } }
  return <section className="card workflow-card"><div className="tabs"><button className={kind === "discover" ? "tab-active" : ""} onClick={() => setKind("discover")}>Discover</button><button className={kind === "validate" ? "tab-active" : ""} onClick={() => setKind("validate")}>Validate</button></div><form onSubmit={start}><label>{kind === "discover" ? "What niche should we explore?" : "What idea should we validate?"}<textarea required value={idea} onChange={(event) => setIdea(event.target.value)} placeholder="Describe the question in one sentence" /></label><button type="submit">Start {kind}</button></form>{error && <p className="error">{error}</p>}<LiveProgress events={events} /></section>;
}
