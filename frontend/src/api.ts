export function apiBaseUrl(): string {
  const value = window.__APP_CONFIG__?.M1_API_BASE_URL ?? "";
  return value === "__M1_API_BASE_URL__" ? "" : value.replace(/\/$/, "");
}

export function apiUrl(path: string): string {
  return `${apiBaseUrl()}${path.startsWith("/") ? path : `/${path}`}`;
}

export function authHeaders(token: string | null): HeadersInit {
  return token ? { Authorization: `Bearer ${token}` } : {};
}
