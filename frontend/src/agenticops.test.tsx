import { render, screen, waitFor } from "@testing-library/react";
import { beforeEach, expect, test, vi } from "vitest";
import { AgenticOpsDashboard } from "./components/AgenticOpsDashboard";

beforeEach(() => {
  window.__APP_CONFIG__ = { M1_API_BASE_URL: "https://api.example.test" };
  vi.stubGlobal("fetch", vi.fn().mockResolvedValue({ ok: true, json: async () => ({ runs: { total: 2, events: 3 }, spend_usd: { total: 1.2, average_per_run: 0.6 }, latency_ms: { average: 120, max: 200 }, cache_hit_rate: 0.5, evaluation: { cases: 4, passed: 4, pass_rate: 1 }, drift: {}, recent_runs: ["r1"] }) }));
});

test("AgenticOps dashboard renders runtime metrics and recent runs", async () => {
  render(<AgenticOpsDashboard token="token" />);
  await waitFor(() => expect(screen.getByText("Operational dashboard")).toBeInTheDocument());
  expect(screen.getByText("$1.20")).toBeInTheDocument();
  expect(screen.getByText("r1")).toBeInTheDocument();
  expect(fetch).toHaveBeenCalledWith("https://api.example.test/ops/dashboard", expect.objectContaining({ headers: expect.objectContaining({ Authorization: "Bearer token" }) }));
});

test("AgenticOps distinguishes missing measurements from zero performance", async () => {
  vi.stubGlobal("fetch", vi.fn().mockResolvedValue({ ok: true, json: async () => ({ runs: { total: 0, events: 0 }, spend_usd: { total: null, average_per_run: null }, latency_ms: { average: null, max: null }, cache_hit_rate: 0, evaluation: { cases: 0, passed: 0, pass_rate: 0 }, drift: {}, recent_runs: [] }) }));
  render(<AgenticOpsDashboard token="token" />);
  expect(await screen.findByText("Not run")).toBeInTheDocument();
  expect(screen.getByText("Not measured")).toBeInTheDocument();
});
