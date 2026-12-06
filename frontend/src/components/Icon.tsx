const paths: Record<string, string> = {
  spark: "m12 3 2.4 6.6L21 12l-6.6 2.4L12 21l-2.4-6.6L3 12l6.6-2.4L12 3Z",
  research: "M10 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14Zm5-2 5 5",
  profile: "M20 21v-2a6 6 0 0 0-6-6h-4a6 6 0 0 0-6 6v2M16 6a4 4 0 1 1-8 0 4 4 0 0 1 8 0Z",
  history: "M4 5h16v16H4V5Zm3-3h10M8 10h8M8 14h6",
  chart: "M4 3v17h17M8 15v-4m5 4V7m5 8v-6",
  arrow: "M5 12h14m-6-6 6 6-6 6",
  menu: "M4 6h16M4 12h16M4 18h16",
  logout: "M9 4H4v16h5m5-13 5 5-5 5m-6-5h11",
  sun: "M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8Zm0-6v2m0 16v2M2 12h2m16 0h2M5 5l1 1m12 12 1 1M5 19l1-1M18 6l1-1",
  check: "m5 12 4 4L19 6",
};
export function Icon({ name }: { name: string }) {
  return <svg className="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"
    strokeWidth="1.65" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
    <path d={paths[name] ?? paths.spark} />
  </svg>;
}
export function LoadingState({ label }: { label: string }) {
  return <div className="loading-state" role="status" aria-live="polite">
    <span>{label}</span><div className="skeleton" /><div className="skeleton short" />
  </div>;
}
