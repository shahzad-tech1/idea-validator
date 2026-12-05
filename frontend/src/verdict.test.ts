import { expect, test } from "vitest";
import { DIMENSIONS, verdictTone } from "./verdict";

test("maps all decision states to visible tones", () => { expect(verdictTone("GO")).toBe("positive"); expect(verdictTone("PIVOT")).toBe("caution"); expect(verdictTone("NO-GO")).toBe("negative"); expect(verdictTone("INSUFFICIENT EVIDENCE")).toBe("muted"); });
test("comparison contract covers all six dimensions", () => { expect(DIMENSIONS).toHaveLength(6); expect(DIMENSIONS).toContain("learning"); });
