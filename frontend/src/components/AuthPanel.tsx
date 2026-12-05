import { FormEvent, useState } from "react";
import { ApiClient, saveToken } from "../client";

export function AuthPanel({ onAuthenticated }: { onAuthenticated: () => void }) {
  const [mode, setMode] = useState<"login" | "register">("login");
  const [email, setEmail] = useState(""); const [password, setPassword] = useState(""); const [error, setError] = useState("");
  async function submit(event: FormEvent) { event.preventDefault(); setError(""); try { const body = await new ApiClient().request<{ token: string }>(`/auth/${mode === "login" ? "login" : "register"}`, { method: "POST", body: JSON.stringify({ email, password }) }); saveToken(body.token); onAuthenticated(); } catch (reason) { setError(reason instanceof Error ? reason.message : "Authentication failed"); } }
  return <form className="form-card" onSubmit={submit}><p className="eyebrow">{mode === "login" ? "Welcome back" : "Create account"}</p><h2>{mode === "login" ? "Sign in" : "Start your workspace"}</h2><label>Email<input required type="email" value={email} onChange={(event) => setEmail(event.target.value)} /></label><label>Password<input required minLength={8} type="password" value={password} onChange={(event) => setPassword(event.target.value)} /></label>{error && <p className="error">{error}</p>}<button type="submit">{mode === "login" ? "Sign in" : "Sign up"}</button><button type="button" className="link-button" onClick={() => setMode(mode === "login" ? "register" : "login")}>{mode === "login" ? "Need an account? Sign up" : "Already registered? Sign in"}</button></form>;
}
