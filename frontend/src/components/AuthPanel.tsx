import { FormEvent, useState } from "react";
import { ApiClient, saveToken } from "../client";

export function AuthPanel({ onAuthenticated }: { onAuthenticated: () => void }) {
  const [mode, setMode] = useState<"login" | "register">("login");
  const [email, setEmail] = useState(""); const [password, setPassword] = useState(""); const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  async function submit(event: FormEvent) {
    event.preventDefault();
    if (busy) return;
    setBusy(true); setError("");
    try {
      const body = await new ApiClient().request<{ token: string }>(`/auth/${mode === "login" ? "login" : "register"}`, { method: "POST", body: JSON.stringify({ email, password }) });
      saveToken(body.token); onAuthenticated();
    } catch (reason) { setError(reason instanceof Error ? reason.message : "Authentication failed"); }
    finally { setBusy(false); }
  }
  return <form className="form-card" onSubmit={submit} aria-busy={busy}>
    <p className="eyebrow">{mode === "login" ? "Welcome back" : "Create account"}</p>
    <h2>{mode === "login" ? "Sign in to your workspace" : "Start your workspace"}</h2>
    <p className="muted auth-form-description">Your research, evidence, and decisions in one place.</p>
    <label>Email<input required type="email" autoComplete="email" placeholder="you@company.com" value={email} onChange={(event) => setEmail(event.target.value)} /></label>
    <label>Password<input required minLength={8} type="password" autoComplete={mode === "login" ? "current-password" : "new-password"} placeholder="At least 8 characters" value={password} onChange={(event) => setPassword(event.target.value)} /></label>
    {error && <p className="error" role="alert">{error}</p>}
    <button type="submit" disabled={busy}>{busy ? "Please wait…" : mode === "login" ? "Sign in" : "Sign up"}</button>
    <button type="button" disabled={busy} className="link-button" onClick={() => { setError(""); setMode(mode === "login" ? "register" : "login"); }}>{mode === "login" ? "Need an account? Sign up" : "Already registered? Sign in"}</button>
  </form>;
}
