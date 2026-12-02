import { apiUrl, authHeaders } from "./api";

export type Profile = { user_id: string; skills: string[]; hours_per_week: number; weeks_available: number; team_size: number; compute: string; goal: string; interests: string[]; profile_version: number };

export class ApiClient {
  constructor(private readonly token: string | null = null) {}

  async request<T>(path: string, init: RequestInit = {}): Promise<T> {
    const response = await fetch(apiUrl(path), { ...init, headers: { "Content-Type": "application/json", ...authHeaders(this.token), ...init.headers } });
    const body = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(body.detail?.message ?? body.detail ?? `Request failed (${response.status})`);
    return body as T;
  }
}

export function saveToken(token: string): void { sessionStorage.setItem("idea-validator-token", token); }
export function loadToken(): string | null { return sessionStorage.getItem("idea-validator-token"); }
