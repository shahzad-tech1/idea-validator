import { cleanup, fireEvent, render, screen, waitFor, within } from "@testing-library/react";
import { afterEach, expect, test, vi } from "vitest";
import { IdeaLibrary } from "./components/IdeaLibrary";

const verdict = { verdict: "GO", stability: "STABLE", score: 75, confidence: 0.8, gates: {}, scores: [{ dimension: "demand_pain", score: 4, evidence_ids: ["e1"] }] };
const ideas = [{ idea_id: "one", title: "First", summary: "Summary one", version: 2, label: "GO" }, { idea_id: "two", title: "Second", summary: "Summary two", version: 1, label: "GO" }];
const history = { versions: [{ version: 2, kind: "whatif", label: "GO", verdict, change: { dimension: "demand_pain", new_score: 4 } }, { version: 1, kind: "validate", label: "GO", verdict, change: null }], evidence: [{ evidence_id: "e1", source: "Source", url: "https://example.com", quote: "Evidence" }], limitations: ["Limited data"] };
const json = (body: unknown, status = 200) => new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } });
afterEach(() => { cleanup(); vi.unstubAllGlobals(); });

test("compares selected ideas and shows saved versions and missing scores", async () => {
  const fetcher = vi.fn(async (url: string | URL | Request) => String(url).startsWith("/compare")
    ? json({ ideas: [{ id: "one", title: "First", version: 2, scores: { demand_pain: 4 } }, { id: "two", title: "Second", version: 1, scores: {} }] })
    : json({ items: ideas }));
  vi.stubGlobal("fetch", fetcher);
  render(<IdeaLibrary token="secret" />);
  fireEvent.click(await screen.findByRole("checkbox", { name: "Compare First" }));
  fireEvent.click(screen.getByRole("checkbox", { name: "Compare Second" }));
  const comparison = (await screen.findByRole("heading", { name: "Compare ideas" })).closest("section")!;
  expect(within(comparison).getByText("First (v2)")).toBeInTheDocument();
  expect(within(comparison).getByText("4.0/5")).toBeInTheDocument();
  expect(within(comparison).getAllByText("—").length).toBeGreaterThan(0);
  expect(fetcher).toHaveBeenCalledWith("/compare?idea_ids=one,two", expect.objectContaining({ headers: expect.objectContaining({ Authorization: "Bearer secret" }) }));
});

test("history selects the latest version and saves a what-if with its base version", async () => {
  const fetcher = vi.fn(async (url: string | URL | Request, init?: RequestInit) => {
    if (init?.method === "POST") return json({}, 201);
    return json(String(url).endsWith("/versions") ? history : { items: ideas });
  });
  vi.stubGlobal("fetch", fetcher);
  render(<IdeaLibrary token="secret" />);
  fireEvent.click(await screen.findByRole("button", { name: "First" }));
  expect(await screen.findByText("Hypothetical demand_pain score · 4/5")).toBeInTheDocument();
  fireEvent.change(screen.getByLabelText("Saved version"), { target: { value: "1" } });
  expect(screen.queryByText(/Create a version from/)).not.toBeInTheDocument();
  fireEvent.change(screen.getByLabelText("Saved version"), { target: { value: "2" } });
  fireEvent.change(screen.getByLabelText("Hypothetical score (0–5)"), { target: { value: "3.5" } });
  fireEvent.click(screen.getByRole("button", { name: "Save What-If version" }));
  await waitFor(() => expect(fetcher.mock.calls.some(([url, init]) => String(url) === "/ideas/one/whatif" && JSON.parse(String(init?.body)).base_version === 2 && JSON.parse(String(init?.body)).new_score === 3.5)).toBe(true));
  await waitFor(() => expect(fetcher.mock.calls.filter(([url]) => String(url).endsWith("/versions")).length).toBeGreaterThan(1));
});

test("challenge submits cited evidence and displays conflict errors", async () => {
  const fetcher = vi.fn(async (url: string | URL | Request, init?: RequestInit) => init?.method === "POST" ? json({ detail: "The idea has changed. Reload its history." }, 409) : json(String(url).endsWith("/versions") ? history : { items: ideas }));
  vi.stubGlobal("fetch", fetcher);
  render(<IdeaLibrary token="secret" />);
  fireEvent.click(await screen.findByRole("button", { name: "First" }));
  fireEvent.change(await screen.findByLabelText("Change type"), { target: { value: "challenge" } });
  fireEvent.change(screen.getByLabelText("Objection"), { target: { value: "  The market is smaller  " } });
  fireEvent.click(screen.getByRole("button", { name: "Save Challenge version" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("Reload its history");
  const post = fetcher.mock.calls.find(([url]) => String(url).endsWith("/challenge"));
  expect(JSON.parse(String(post?.[1]?.body))).toMatchObject({ base_version: 2, claim: "The market is smaller", evidence_ids: ["e1"] });
});

test("challenge inserts the excerpt from the selected evidence", async () => {
  const evidence = [...history.evidence, { evidence_id: "e2", source: "Another source", url: "https://example.org", quote: "A different cited excerpt" }];
  const fetcher = vi.fn(async (url: string | URL | Request, init?: RequestInit) => init?.method === "POST"
    ? json({}, 201) : json(String(url).endsWith("/versions") ? { ...history, evidence } : { items: ideas }));
  vi.stubGlobal("fetch", fetcher);
  render(<IdeaLibrary token="secret" />);
  fireEvent.click(await screen.findByRole("button", { name: "First" }));
  fireEvent.change(await screen.findByLabelText("Change type"), { target: { value: "challenge" } });
  expect(screen.getByText("Enter an exact excerpt from the selected supporting evidence.")).toBeInTheDocument();
  fireEvent.change(screen.getByLabelText("Supporting evidence"), { target: { value: "e2" } });
  fireEvent.click(screen.getByRole("button", { name: "Use selected evidence excerpt" }));
  expect(screen.getByLabelText("Objection")).toHaveValue("A different cited excerpt");
  fireEvent.click(screen.getByRole("button", { name: "Save Challenge version" }));
  await waitFor(() => expect(fetcher.mock.calls.some(([url, init]) => String(url).endsWith("/challenge") &&
    JSON.parse(String(init?.body)).claim === "A different cited excerpt" &&
    JSON.parse(String(init?.body)).evidence_ids[0] === "e2")).toBe(true));
});
