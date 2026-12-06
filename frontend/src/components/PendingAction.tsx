import { FormEvent, useState } from "react";

export type BudgetForecast = {
  operation: string; steps: number; pages: number; estimated_tokens: number; estimated_cost_usd: number; basis: string;
};
export type ClarificationQuestion = { question_id: string; question: string; reason: string };
export type PendingRun = {
  kind: "approval" | "input"; operation?: string; forecast?: BudgetForecast; questions?: ClarificationQuestion[];
};

export function PendingAction({ pending, busy, onDecision, onAnswer }: {
  pending: PendingRun; busy: boolean;
  onDecision: (decision: "approve" | "decline") => void;
  onAnswer: (answer: string) => void;
}) {
  const [answers, setAnswers] = useState<Record<string, string>>({});
  if (pending.kind === "approval") {
    const forecast = pending.forecast;
    return <section className="budget-card" aria-label="Approval required">
      <strong>{forecast?.operation ?? pending.operation ?? "This step"} needs your approval</strong>
      {forecast && <ul>
        <li>Public pages to fetch: {forecast.pages}</li>
        <li>Agent steps: {forecast.steps}</li>
        <li>Estimated text processed: ~{forecast.estimated_tokens.toLocaleString()} tokens</li>
        <li>Estimated cost: ${forecast.estimated_cost_usd.toFixed(2)}</li>
      </ul>}
      {forecast?.basis && <p className="muted">{forecast.basis}</p>}
      <button disabled={busy} onClick={() => onDecision("approve")}>Approve</button>
      <button disabled={busy} className="secondary" onClick={() => onDecision("decline")}>Decline</button>
    </section>;
  }
  const questions = pending.questions ?? [];
  const submit = (event: FormEvent) => {
    event.preventDefault();
    const text = questions.map((q) => (answers[q.question_id] ?? "").trim()).filter(Boolean).join(". ");
    if (text) onAnswer(text);
  };
  const complete = questions.length > 0 && questions.every((q) => (answers[q.question_id] ?? "").trim());
  return <form className="budget-card" aria-label="Clarifying questions" onSubmit={submit}>
    <strong>A few details are needed before validation</strong>
    {questions.map((q) => <label key={q.question_id}>{q.question}
      <input value={answers[q.question_id] ?? ""} disabled={busy} maxLength={600}
        onChange={(event) => setAnswers((previous) => ({ ...previous, [q.question_id]: event.target.value }))} />
      <small className="muted">{q.reason}</small>
    </label>)}
    <button type="submit" disabled={busy || !complete}>Continue validation</button>
  </form>;
}
