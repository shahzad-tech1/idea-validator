export type VerdictState = "GO" | "PIVOT" | "NO-GO" | "INSUFFICIENT EVIDENCE";
export const DIMENSIONS = ["demand_pain", "competition", "differentiation", "feasibility", "risk", "learning"] as const;
export function verdictTone(verdict: VerdictState): "positive" | "caution" | "negative" | "muted" { return verdict === "GO" ? "positive" : verdict === "PIVOT" ? "caution" : verdict === "NO-GO" ? "negative" : "muted"; }
