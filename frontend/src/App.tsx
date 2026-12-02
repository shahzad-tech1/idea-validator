import { useState } from "react";
import { apiBaseUrl } from "./api";
import "./styles.css";

export function App() {
  const [signedIn, setSignedIn] = useState(false);
  return (
    <main className="shell">
      <header className="topbar">
        <div><span className="eyebrow">M1 · Idea Validator</span><h1>Turn a hunch into a decision.</h1></div>
        <span className="api-status" title="Runtime API base URL">API: {apiBaseUrl() || "same origin"}</span>
      </header>
      {!signedIn ? (
        <section className="card hero-card">
          <p className="eyebrow">Discover · Validate · Learn</p>
          <h2>Build the evidence before you build the product.</h2>
          <p className="muted">Sign in to save your profile, run focused research, and inspect a transparent Go / No-Go verdict.</p>
          <button onClick={() => setSignedIn(true)}>Continue to workspace</button>
        </section>
      ) : <Workspace />}
    </main>
  );
}

function Workspace() {
  return <section className="workspace"><aside className="card nav-card"><p className="eyebrow">Workspace</p><button className="nav-active">Profile</button><button>Discover</button><button>Validate</button><button>History</button></aside><section className="card"><p className="eyebrow">Ready when you are</p><h2>Your evidence workspace</h2><p className="muted">Complete your profile, then start a Discover or Validate run.</p></section></section>;
}
