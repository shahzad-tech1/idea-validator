import { useEffect, useState } from "react";
import { AuthPanel } from "./components/AuthPanel";
import { loadToken, ApiClient, Profile } from "./client";
import { ProfileForm } from "./components/ProfileForm";
import { WorkflowPanel } from "./components/WorkflowPanel";
import { IdeaLibrary } from "./components/IdeaLibrary";
import { AgenticOpsDashboard } from "./components/AgenticOpsDashboard";
import { Icon, LoadingState } from "./components/Icon";
import "./styles.css";

export function App() {
  const [token, setToken] = useState(loadToken());
  const [dark, setDark] = useState(() => localStorage.getItem("idea-validator-theme") === "dark");
  useEffect(() => {
    document.documentElement.dataset.theme = dark ? "dark" : "light";
    localStorage.setItem("idea-validator-theme", dark ? "dark" : "light");
  }, [dark]);
  return <main className={token ? "shell" : "shell auth-shell"}>
    <a className="skip-link" href="#workspace-content">Skip to content</a>
    <header className="topbar">
      <div className="brand"><span className="brand-mark"><Icon name="spark" /></span>idea<span className="brand-light">validator</span><span className="brand-divider" /><span className="brand-caption">Research workspace</span></div>
      <div className="topbar-actions"><span className="workspace-status"><span /> Personal workspace</span>
        <button className="icon-button" aria-label={dark ? "Switch to light theme" : "Switch to dark theme"} onClick={() => setDark(!dark)}><Icon name="sun" /></button></div>
    </header>
    {!token ? <section className="auth-layout" id="workspace-content">
      <div className="auth-story">
        <p className="eyebrow"><span className="tiny-rule" /> Evidence before investment</p>
        <h1>A clearer view of<br />your next idea.</h1>
        <p className="auth-description">Explore the market. Inspect the evidence.<br />Make a decision you can explain.</p>
        <div className="research-map" aria-label="Research process">
          <div className="map-node"><Icon name="research" /><div><strong>Start with a question</strong><span>A niche to explore or an idea to validate</span></div></div>
          <div className="map-connector" />
          <div className="map-node"><Icon name="history" /><div><strong>Follow the evidence</strong><span>Source-linked research and six dimensions</span></div></div>
          <div className="map-connector" />
          <div className="map-node"><Icon name="check" /><div><strong>Decide with context</strong><span>A verdict, its confidence, and what comes next</span></div></div>
        </div>
        <p className="auth-footnote">Built for considered decisions. Every source stays inspectable.</p>
      </div>
      <div className="auth-panel"><AuthPanel onAuthenticated={() => setToken(loadToken())} /></div>
    </section> : <Workspace token={token} onSignOut={() => { sessionStorage.removeItem("idea-validator-token"); setToken(null); }} />}
  </main>;
}

const pages = [
  { name: "Discover / Validate", icon: "research", title: "Research", description: "A good idea starts with a better question." },
  { name: "History", icon: "history", title: "Your idea library", description: "Revisit decisions. Compare possibilities. Keep the context." },
  { name: "Profile", icon: "profile", title: "Your builder profile", description: "Research shaped around your skills, time, and goals." },
  { name: "AgenticOps", icon: "chart", title: "Workspace activity", description: "Inspect real workflow traces and operational measurements." },
];
function Workspace({ token, onSignOut }: { token: string; onSignOut: () => void }) {
  const [profile, setProfile] = useState<Profile | null>(null);
  const [page, setPage] = useState("Discover / Validate");
  const [collapsed, setCollapsed] = useState(false);
  const [error, setError] = useState("");
  useEffect(() => {
    const controller = new AbortController();
    new ApiClient(token).request<Profile>("/profile", { signal: controller.signal })
      .then(value => { if (!controller.signal.aborted) setProfile(value); })
      .catch(reason => { if (!controller.signal.aborted) setError(reason.message); });
    return () => controller.abort();
  }, [token]);
  if (error) return <div className="card"><p role="alert">{error}</p><button onClick={onSignOut}>Sign out</button></div>;
  if (!profile) return <LoadingState label="Loading your profile…" />;
  const current = pages.find(item => item.name === page)!;
  return <section className={collapsed ? "workspace sidebar-collapsed" : "workspace"}>
    <aside className="nav-card">
      <div className="nav-heading"><span>Workspace</span><button className="icon-button" aria-label={collapsed ? "Expand sidebar" : "Collapse sidebar"} aria-expanded={!collapsed} onClick={() => setCollapsed(!collapsed)}><Icon name="menu" /></button></div>
      <nav aria-label="Workspace navigation">{pages.map(item =>
        <button key={item.name} className={page === item.name ? "nav-active" : ""} aria-label={item.name} title={item.name}
          aria-current={page === item.name ? "page" : undefined} onClick={() => setPage(item.name)}>
          <Icon name={item.icon} /><span className="nav-label">{item.name}</span>
        </button>)}</nav>
      <div className="nav-bottom"><div className="profile-note"><span className="avatar"><Icon name="profile" /></span><div><strong>Builder workspace</strong><small>Profile v{profile.profile_version}</small></div></div>
        <button aria-label="Sign out" title="Sign out" onClick={onSignOut}><Icon name="logout" /><span className="nav-label">Sign out</span></button>
      </div>
    </aside>
    <div className="main-column" id="workspace-content" tabIndex={-1}>
      <header className="page-heading"><p className="eyebrow">Workspace <span>/</span> {current.title}</p><h1>{current.title}</h1><p>{current.description}</p></header>
      <div className="page-content" key={page}>
        {page === "Profile" && <ProfileForm token={token} profile={profile} onSaved={setProfile} />}
        {page === "Discover / Validate" && <WorkflowPanel token={token} profile={profile} openHistory={() => setPage("History")} />}
        {page === "History" && <IdeaLibrary token={token} />}
        {page === "AgenticOps" && <AgenticOpsDashboard token={token} />}
      </div>
      <footer className="workspace-footer"><span>Idea Validator</span><span>Evidence first. Always.</span></footer>
    </div>
  </section>;
}
