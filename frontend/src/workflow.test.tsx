import { act, cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, test, vi } from "vitest";
import { WorkflowPanel } from "./components/WorkflowPanel";
import { Profile } from "./client";

const profile: Profile = { user_id: "u1", profile_version: 1, skills: ["Python"], hours_per_week: 10, weeks_available: 8, team_size: 1, compute: "laptop", goal: "portfolio", interests: [] };
const queued = { run_id: "run-1", profile_version: 1, status: "queued" };
const result = {
  ideas: [{ title: "Document helper", summary: "A focused research tool", verdict: {
    verdict: "GO", stability: "STABLE", score: 78, confidence: 0.8,
    gates: { evidence: "pass" }, scores: [{ dimension: "demand_pain", score: 4, evidence_ids: ["e1"] }],
  } }],
  evidence: [{ evidence_id: "e1", source: "Research paper", url: "https://example.com/paper", quote: "Users need a better tool." }],
  limitations: ["Small evidence sample"],
};
const json = (body: unknown, status = 200) => new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } });
const fetchMock = vi.fn<typeof fetch>();
async function flush() { await act(async () => { for (let i = 0; i < 20; i++) await Promise.resolve(); }); }
async function tick(ms = 500) { await act(async () => { await vi.advanceTimersByTimeAsync(ms); }); }
function submit() {
  fireEvent.change(screen.getByRole("textbox"), { target: { value: "  document research  " } });
  fireEvent.click(screen.getByRole("button", { name: /^Start/ }));
}
function setup(poll = () => json({ ...queued, status: "completed", result }), stream?: () => Response) {
  fetchMock.mockImplementation(async (url, init) => {
    if (init?.method === "POST") return json(queued, 202);
    if (String(url).endsWith("/events")) return stream?.() ?? new Response("");
    return poll();
  });
  return render(<WorkflowPanel token="token" profile={profile} />);
}
beforeEach(() => { vi.useFakeTimers(); vi.stubGlobal("fetch", fetchMock); });
afterEach(() => { cleanup(); vi.useRealTimers(); vi.unstubAllGlobals(); fetchMock.mockReset(); });

describe("workflow execution", () => {
  test("keeps Discover and Validate inputs separate when switching tabs", async () => {
    setup();
    fireEvent.change(screen.getByRole("textbox"), { target: { value: "education tools" } });
    fireEvent.click(screen.getByRole("button", { name: "Validate" }));
    expect(screen.getByRole("textbox")).toHaveValue("");
    fireEvent.change(screen.getByRole("textbox"), { target: { value: "a study planner" } });
    fireEvent.click(screen.getByRole("button", { name: "Discover" }));
    expect(screen.getByRole("textbox")).toHaveValue("education tools");
    fireEvent.click(screen.getByRole("button", { name: "Validate" }));
    expect(screen.getByRole("textbox")).toHaveValue("a study planner");
    fireEvent.click(screen.getByRole("button", { name: "Start validate" }));
    await flush();
    expect(JSON.parse(fetchMock.mock.calls[0][1]?.body as string)).toEqual({ profile, idea: "a study planner" });
  });

  test.each(["discover", "validate"])("%s sends the right input and renders completed verdict and evidence", async (kind) => {
    setup();
    if (kind === "validate") fireEvent.click(screen.getByRole("button", { name: "Validate" }));
    submit(); await flush();
    const post = fetchMock.mock.calls[0];
    expect(post[0]).toBe(`/${kind}`);
    expect(JSON.parse(post[1]?.body as string)).toEqual({ profile, [kind === "discover" ? "niche_wish" : "idea"]: "document research" });
    expect(post[1]?.headers).toMatchObject({ Authorization: "Bearer token" });
    expect(screen.getByRole("button", { name: "Running…" })).toBeDisabled();
    await tick();
    expect(screen.getByText("Document helper")).toBeInTheDocument();
    expect(screen.getByText("GO")).toBeInTheDocument();
    expect(screen.getAllByRole("link", { name: "Research paper" })).toHaveLength(2);
    expect(screen.getByText("Users need a better tool.")).toBeInTheDocument();
    expect(screen.getByText("Small evidence sample")).toBeInTheDocument();
    expect(screen.getByRole("button", { name: `Start ${kind}` })).toBeEnabled();
    const count = fetchMock.mock.calls.length;
    await tick(2000);
    expect(fetchMock).toHaveBeenCalledTimes(count);
  });

  test("suppresses duplicate submits and waits through running status", async () => {
    let polls = 0;
    setup(() => json(++polls === 1 ? { ...queued, status: "running" } : { ...queued, status: "completed", result }));
    submit();
    fireEvent.submit(screen.getByRole("textbox").closest("form")!);
    await flush(); await tick();
    expect(screen.getByText("Run status: running")).toBeInTheDocument();
    expect(fetchMock.mock.calls.filter(([, init]) => init?.method === "POST")).toHaveLength(1);
    await tick();
    expect(screen.getByText("GO")).toBeInTheDocument();
  });

  test("renders chunked JSON SSE before completion and cancels its reader", async () => {
    let source!: ReadableStreamDefaultController<Uint8Array>;
    const cancel = vi.fn();
    setup(() => json({ ...queued, status: "running" }), () => new Response(new ReadableStream({ start(controller) { source = controller; }, cancel })));
    submit(); await flush();
    const event = { event: "research", run_id: "run-1", step_id: 1, agent: "Retriever", status: "running", cost_usd: 0.01, message: "Searching evidence" };
    const payload = `event: research\r\ndata: ${JSON.stringify(event)}\r\n\r\n`;
    await act(async () => { source.enqueue(new TextEncoder().encode(payload.slice(0, 35))); });
    expect(screen.queryByText("Searching evidence")).not.toBeInTheDocument();
    await act(async () => { source.enqueue(new TextEncoder().encode(payload.slice(35))); });
    expect(screen.getByText("Searching evidence")).toBeInTheDocument();
    cleanup(); await flush();
    expect(cancel).toHaveBeenCalledTimes(1);
  });

  test("stream failure falls back to polling", async () => {
    setup(undefined, () => new Response("unavailable", { status: 503 }));
    submit(); await flush();
    expect(screen.getByText(/Live progress is unavailable/)).toBeInTheDocument();
    await tick(); expect(screen.getByText("GO")).toBeInTheDocument();
  });

  test.each([401, 409, 500])("handles polling HTTP %i and stops", async (code) => {
    setup(() => json({ detail: { message: "Backend unavailable" } }, code));
    submit(); await flush(); await tick();
    expect(screen.getByRole("alert")).toHaveTextContent(code === 409 ? "Your profile changed" : code === 401 ? "Your session expired" : "Backend unavailable");
    expect(screen.getByRole("button", { name: "Start discover" })).toBeEnabled();
    const count = fetchMock.mock.calls.length; await tick(2000);
    expect(fetchMock).toHaveBeenCalledTimes(count);
  });

  test("renders terminal failure and allows retry", async () => {
    setup(() => json({ ...queued, status: "failed", error: "Not enough source material" }));
    submit(); await flush(); await tick();
    expect(screen.getByRole("alert")).toHaveTextContent("Not enough source material");
    fireEvent.click(screen.getByRole("button", { name: "Start discover" })); await flush();
    expect(screen.queryByRole("alert")).not.toBeInTheDocument();
  });

  test("stops indefinitely queued runs after three minutes", async () => {
    setup(() => json(queued)); submit(); await flush(); await tick(170_000);
    expect(screen.queryByRole("alert")).not.toBeInTheDocument();
    await tick(10_000);
    expect(screen.getByRole("alert")).toHaveTextContent("timed out");
    expect(screen.getByRole("button", { name: "Start discover" })).toBeEnabled();
    const count = fetchMock.mock.calls.length; await tick(1000);
    expect(fetchMock).toHaveBeenCalledTimes(count);
  });

  test("aborts outstanding requests and suppresses results after profile changes", async () => {
    const view = setup(); submit(); await flush();
    const signal = fetchMock.mock.calls[0][1]?.signal;
    view.rerender(<WorkflowPanel token="token" profile={{ ...profile, profile_version: 2 }} />);
    expect(signal?.aborted).toBe(true);
    await tick(2000);
    expect(screen.queryByText("GO")).not.toBeInTheDocument();
    expect(screen.getByRole("button", { name: "Start discover" })).toBeEnabled();
  });

  test("aborts requests on unmount", async () => {
    const view = setup(); submit(); await flush();
    const signals = fetchMock.mock.calls.map(([, init]) => init?.signal);
    const count = fetchMock.mock.calls.length;
    view.unmount(); await tick(2000);
    expect(signals.every((signal) => signal?.aborted)).toBe(true);
    expect(fetchMock).toHaveBeenCalledTimes(count);
  });

  test("reports a completed run missing its result", async () => {
    setup(() => json({ ...queued, status: "completed" }));
    submit(); await flush(); await tick();
    expect(screen.getByRole("alert")).toHaveTextContent("did not include results");
  });

  test("renders insufficient evidence reasons and multiple cards", async () => {
    setup(() => json({ ...queued, status: "completed", result: { ...result, ideas: [result.ideas[0], {
      ...result.ideas[0], title: "Alternative", verdict: { ...result.ideas[0].verdict, verdict: "INSUFFICIENT EVIDENCE", hard_gate_results: [{ gate: "evidence", passed: false, reason: "Missing independent sources" }] },
    }] } }));
    submit(); await flush(); await tick();
    expect(screen.getByText("GO")).toBeInTheDocument();
    expect(screen.getByText("INSUFFICIENT EVIDENCE")).toBeInTheDocument();
    expect(screen.getByText(/Missing evidence: Missing independent sources/)).toBeInTheDocument();
  });

  test("switching tabs clears previous results and errors while retaining inputs", async () => {
    setup(); submit(); await flush(); await tick();
    expect(screen.getByText("Document helper")).toBeInTheDocument();
    fireEvent.click(screen.getByRole("button", { name: "Validate" }));
    expect(screen.queryByText("Document helper")).not.toBeInTheDocument();
    expect(screen.queryByText(/Run status:/)).not.toBeInTheDocument();
    expect(screen.getByRole("textbox")).toHaveValue("");
    fireEvent.click(screen.getByRole("button", { name: "Discover" }));
    expect(screen.getByRole("textbox")).toHaveValue("  document research  ");
    expect(screen.getByRole("button", { name: "Discover" })).toHaveAttribute("aria-pressed", "true");
  });
});
