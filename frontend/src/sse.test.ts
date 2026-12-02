import { expect, test } from "vitest";
import { parseSsePayload } from "./sse";

test("parses progress events and ignores malformed blocks", () => {
  const events = parseSsePayload("event: progress\ndata: {\"event\":\"progress\",\"run_id\":\"r1\",\"step_id\":1,\"agent\":\"scout\",\"status\":\"running\",\"cost_usd\":0.1,\"message\":\"Searching\"}\n\ndata: not-json\n\n");
  expect(events).toHaveLength(1); expect(events[0].agent).toBe("scout");
});
