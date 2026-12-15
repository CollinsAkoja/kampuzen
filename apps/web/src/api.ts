export type University = { id: string; name: string; slug: string }
export type User = { id: string; email: string; status: string; university_id: string; created_at: string }
export type TokenResponse = { access_token: string; token_type: string; expires_at: string }
export type Verification = { id: string; method: string; status: string; created_at: string }
export type PublicProfile = { handle: string; bio: string | null; visibility_mode: 'open' | 'pseudonymous' | 'anonymous'; university_slug: string; created_at: string }
export type SessionInfo = { id: string; device_name: string; expires_at: string; revoked_at: string | null }

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000'

async function request<T>(path: string, options: RequestInit = {}): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers: { 'Content-Type': 'application/json', ...(options.headers ?? {}) },
  })
  if (!response.ok) {
    const body = await response.json().catch(() => ({})) as { detail?: string }
    throw new Error(body.detail ?? `Request failed with ${response.status}`)
  }
  if (response.status === 204) return undefined as T
  return response.json() as Promise<T>
}

const auth = (token: string) => ({ Authorization: `Bearer ${token}` })

export const api = {
  listUniversities: () => request<University[]>('/api/v1/universities'),
  register: (payload: { email: string; password: string; university_slug: string; legal_name: string; matriculation_reference?: string }) => request<User>('/api/v1/auth/register', { method: 'POST', body: JSON.stringify(payload) }),
  login: (payload: { email: string; password: string; device_name?: string }) => request<TokenResponse>('/api/v1/auth/login', { method: 'POST', body: JSON.stringify(payload) }),
  logout: (token: string) => request<void>('/api/v1/auth/logout', { method: 'POST', headers: auth(token) }),
  verification: (token: string) => request<Verification[]>('/api/v1/identity/verification', { headers: auth(token) }),
  submitVerification: (token: string, method: 'email_domain' | 'manual_review' | 'institutional_api' = 'manual_review') => request<Verification>('/api/v1/identity/verification', { method: 'POST', headers: auth(token), body: JSON.stringify({ method }) }),
  createProfile: (token: string, payload: { handle: string; bio?: string; visibility_mode: PublicProfile['visibility_mode'] }) => request<PublicProfile>('/api/v1/profiles', { method: 'POST', headers: auth(token), body: JSON.stringify(payload) }),
  profile: (token: string) => request<PublicProfile>('/api/v1/profiles/me', { headers: auth(token) }),
  updatePrivacy: (token: string, visibility_mode: PublicProfile['visibility_mode']) => request<PublicProfile>('/api/v1/profiles/me/privacy', { method: 'PATCH', headers: auth(token), body: JSON.stringify({ visibility_mode }) }),
  sessions: (token: string) => request<SessionInfo[]>('/api/v1/auth/sessions', { headers: auth(token) }),
  revokeSession: (token: string, sessionId: string) => request<void>(`/api/v1/auth/sessions/${sessionId}`, { method: 'DELETE', headers: auth(token) }),
  requestPasswordReset: (email: string) => request<{ detail: string }>('/api/v1/auth/password-reset/request', { method: 'POST', body: JSON.stringify({ email }) }),
  confirmPasswordReset: (token: string, newPassword: string) => request<void>('/api/v1/auth/password-reset/confirm', { method: 'POST', body: JSON.stringify({ token, new_password: newPassword }) }),
  deleteAccount: (token: string, password: string) => request<void>('/api/v1/auth/account', { method: 'DELETE', headers: auth(token), body: JSON.stringify({ password }) }),
}
