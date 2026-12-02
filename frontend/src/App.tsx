import { useState } from "react";
import { apiBaseUrl } from "./api";
import { AuthPanel } from "./components/AuthPanel";
import { loadToken, ApiClient, Profile } from "./client";
import { ProfileForm } from "./components/ProfileForm";
import { WorkflowPanel } from "./components/WorkflowPanel";
import { ComparisonView } from "./components/ComparisonView";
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
      ) : <Workspace token={token} />}
    </main>
  );
}

function Workspace({ token }: { token: string }) {
  const [profile, setProfile] = useState<Profile | null>(null);
  const [showOps, setShowOps] = useState(false);
  if (!profile) { void new ApiClient(token).request<Profile>("/profile").then(setProfile); return <section className="card"><p className="muted">Loading your profile…</p></section>; }
  return <section className="workspace"><aside className="card nav-card"><p className="eyebrow">Workspace</p><button className={!showOps ? "nav-active" : ""} onClick={() => setShowOps(false)}>Profile</button><button>Discover</button><button>Validate</button><button>History</button><button className={showOps ? "nav-active" : ""} onClick={() => setShowOps(true)}>AgenticOps</button></aside><div className="main-column">{showOps ? <AgenticOpsDashboard token={token} /> : <><ProfileForm token={token} profile={profile} onSaved={setProfile} /><WorkflowPanel token={token} profile={profile} /><ComparisonView ideas={[]} /></>}</div></section>;
}
