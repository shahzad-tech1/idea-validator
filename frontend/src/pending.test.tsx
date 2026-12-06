import { act, cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, test, vi } from "vitest";
import { WorkflowPanel } from "./components/WorkflowPanel";
import { Profile } from "./client";

const profile: Profile = { user_id: "u1", profile_version: 1, skills: ["Python"], hours_per_week: 10, weeks_available: 8, team_size: 1, compute: "laptop", goal: "portfolio", interests: [] };
const base = { run_id: "run-1", profile_version: 1 };
const result = {
  ideas: [{ title: "Doc helper", summary: "Summary", verdict: {
    verdict: "GO", stability: "STABLE", score: 78, confidence: 0.8, gates: { evidence: "pass" },
    scores: [{ dimension: "demand_pain", score: 4, evidence_ids: ["e1"] }] } }],
  evidence: [{ evidence_id: "e1", source: "hackernews", url: "https://news.ycombinator.com/item?id=1", quote: "Users need it." }],
  limitations: [],
  niches: [{ niche_id: "n1", name: "docs: search", trend: "rising", trend_basis: "publication dates of 2/2 retrieved items", evidence_ids: ["e1"] }],
  debate: { rounds: 2, claims: 4, accepted: 3, rejected: 1, defeated: [{ candidate_id: "c2", reason: "round 2: no verified unmet need" }],
    candidates: [{ candidate_id: "c2", title: "Weak candidate" }] },
};
const forecast = { operation: "on-demand scouting (M4 via M5)", steps: 9, pages: 7, estimated_tokens: 21000, estimated_cost_usd: 0, basis: "1 usable KB items < 3" };
const json = (body: unknown, status = 200) => new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } });
const fetchMock = vi.fn<typeof fetch>();
async function flush() { await act(async () => { for (let i = 0; i < 20; i++) await Promise.resolve(); }); }
async function tick(ms = 500) { await act(async () => { await vi.advanceTimersByTimeAsync(ms); }); }

function setup(paused: object, kind: "discover" | "validate" = "validate") {
  let state: object = { ...base, ...paused };
  const actions: { path: string; body: unknown }[] = [];
  fetchMock.mockImplementation(async (url, init) => {
    const path = String(url);
    if (init?.method === "POST" && (path.endsWith("/approve") || path.endsWith("/answer"))) {
      const body = JSON.parse(init.body as string);
      actions.push({ path, body });
      const declined = body.decision === "decline";
      state = declined ? { ...base, status: "declined", error: "You declined live scouting." }
        : { ...base, status: "completed", result };
      return json({ ...base, status: declined ? "declined" : "running" });
    }
    if (init?.method === "POST") return json({ ...base, status: "queued" }, 202);
    if (path.endsWith("/events")) return new Response("");
    return json(state);
  });
  render(<WorkflowPanel token="token" profile={profile} />);
  if (kind === "validate") fireEvent.click(screen.getByRole("button", { name: "Validate" }));
  fireEvent.change(screen.getByRole("textbox"), { target: { value: "docs helper" } });
  fireEvent.click(screen.getByRole("button", { name: /^Start/ }));
  return actions;
}

beforeEach(() => { vi.useFakeTimers(); vi.stubGlobal("fetch", fetchMock); });
afterEach(() => { cleanup(); vi.useRealTimers(); vi.unstubAllGlobals(); fetchMock.mockReset(); });

describe("paused runs", () => {
  test("shows the budget forecast and approving resumes the run", async () => {
    const actions = setup({ status: "awaiting_approval", pending: { kind: "approval", operation: "scouting", forecast } });
    await flush(); await tick();
    const card = screen.getByRole("region", { name: "Approval required" });
    expect(card).toHaveTextContent("Public pages to fetch: 7");
    expect(card).toHaveTextContent("Estimated cost: $0.00");
    fireEvent.click(screen.getByRole("button", { name: "Approve" }));
    await flush();
    expect(actions).toEqual([{ path: "/runs/run-1/approve", body: { decision: "approve" } }]);
    await tick();
    expect(screen.getByText("Doc helper")).toBeInTheDocument();
    expect(screen.queryByRole("region", { name: "Approval required" })).toBeNull();
  });

  test("declining ends the run with the server's reason", async () => {
    const actions = setup({ status: "awaiting_approval", pending: { kind: "approval", operation: "scouting", forecast } });
    await flush(); await tick();
    fireEvent.click(screen.getByRole("button", { name: "Decline" }));
    await flush(); await tick();
    expect(actions[0].body).toEqual({ decision: "decline" });
    expect(screen.getByText("Run status: declined")).toBeVisible();
    expect(screen.queryByRole("alert")).not.toBeInTheDocument();
  });

  test("the run timeout does not fire while waiting for the user", async () => {
    setup({ status: "awaiting_approval", pending: { kind: "approval", operation: "scouting", forecast } });
    await flush(); await tick();
    await tick(200_000);
    expect(screen.queryByText("The run timed out. Please try again.")).toBeNull();
    expect(screen.getByRole("button", { name: "Approve" })).toBeEnabled();
  });

  test("clarifying questions require answers and resume validation", async () => {
    const questions = [
      { question_id: "target_user", question: "Who is the target user of this idea?", reason: "No target user." },
      { question_id: "core_problem", question: "What problem does it solve?", reason: "Too short." },
    ];
    const actions = setup({ status: "awaiting_input", pending: { kind: "input", questions } });
    await flush(); await tick();
    const submit = screen.getByRole("button", { name: "Continue validation" });
    expect(submit).toBeDisabled();
    fireEvent.change(screen.getByLabelText(/Who is the target user/), { target: { value: "students" } });
    fireEvent.change(screen.getByLabelText(/What problem/), { target: { value: "finding examples" } });
    fireEvent.click(submit);
    await flush();
    expect(actions).toEqual([{ path: "/runs/run-1/answer", body: { answer: "students. finding examples" } }]);
    await tick();
    expect(screen.getByText("Doc helper")).toBeInTheDocument();
  });

  test("completed discover runs show niches and eliminated candidates", async () => {
    setup({ status: "completed", result }, "discover");
    await flush(); await tick();
    expect(screen.getByRole("region", { name: "Niches" })).toHaveTextContent("rising");
    expect(screen.getByRole("region", { name: "Debate" })).toHaveTextContent("Eliminated: Weak candidate");
  });
});
