import { useEffect, useState } from "react";
import { apiBaseUrl } from "./api";
import { AuthPanel } from "./components/AuthPanel";
import { loadToken, ApiClient, Profile } from "./client";
import { ProfileForm } from "./components/ProfileForm";
import { WorkflowPanel } from "./components/WorkflowPanel";
import { IdeaLibrary } from "./components/IdeaLibrary";
import { AgenticOpsDashboard } from "./components/AgenticOpsDashboard";
import "./styles.css";

export function App() {
  const [token, setToken] = useState(loadToken());
  return (
    <main className="shell">
      <header className="topbar">
        <div><span className="eyebrow">M1 · Idea Validator</span><h1>Turn a hunch into a decision.</h1></div>
        <span className="api-status" title="Runtime API base URL">API: {apiBaseUrl() || "same origin"}</span>
      </header>
      {!token ? (
        <section className="card hero-card">
          <p className="eyebrow">Discover · Validate · Learn</p>
          <h2>Build the evidence before you build the product.</h2>
          <p className="muted">Sign in to save your profile, run focused research, and inspect a transparent Go / No-Go verdict.</p>
          <AuthPanel onAuthenticated={() => setToken(loadToken())} />
        </section>
      ) : <Workspace token={token} onSignOut={() => { sessionStorage.removeItem("idea-validator-token"); setToken(null); }} />}
    </main>
  );
}

function Workspace({ token, onSignOut }: { token: string; onSignOut: () => void }) {
  const [profile, setProfile] = useState<Profile | null>(null);
  const [page, setPage] = useState("Discover / Validate");
  const [error, setError] = useState("");
  useEffect(() => {
    const controller = new AbortController();
    new ApiClient(token).request<Profile>("/profile", { signal: controller.signal })
      .then(value => { if (!controller.signal.aborted) setProfile(value); })
      .catch(reason => { if (!controller.signal.aborted) setError(reason.message); });
    return () => controller.abort();
  }, [token]);
  if (error) return <div><p role="alert">{error}</p><button onClick={onSignOut}>Sign out</button></div>;
  if (!profile) return <p role="status">Loading your profile…</p>;
  return <section className="workspace">
    <aside className="card nav-card"><p className="eyebrow">Workspace</p>
      {["Profile", "Discover / Validate", "History", "AgenticOps"].map(item =>
        <button key={item} className={page === item ? "nav-active" : ""} aria-current={page === item ? "page" : undefined} onClick={() => setPage(item)}>{item}</button>)}
      <button onClick={onSignOut}>Sign out</button>
    </aside>
    <div className="main-column">
      {page === "Profile" && <ProfileForm token={token} profile={profile} onSaved={setProfile} />}
      {page === "Discover / Validate" && <WorkflowPanel token={token} profile={profile} openHistory={() => setPage("History")} />}
      {page === "History" && <IdeaLibrary token={token} />}
      {page === "AgenticOps" && <AgenticOpsDashboard token={token} />}
    </div>
  </section>;
}
