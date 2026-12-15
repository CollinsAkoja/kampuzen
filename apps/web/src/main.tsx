import { FormEvent, StrictMode, useEffect, useState } from 'react'
import { createRoot } from 'react-dom/client'
import { api, PublicProfile, SessionInfo, University, Verification } from './api'
import './styles.css'
import { verificationCopy } from './verification'

type View = 'welcome' | 'register' | 'login' | 'verification' | 'profile'
type Notice = { kind: 'error' | 'success' | 'info'; message: string }

const navigation = ['Home', 'Chats', 'Communities', 'CampusConnect', 'VaultDrop', 'Profile']
const tokenKey = 'kampuzen.access_token'


function App() {
  const [view, setView] = useState<View>('welcome')
  const [token, setToken] = useState(() => localStorage.getItem(tokenKey) ?? '')
  const [notice, setNotice] = useState<Notice | null>(null)
  const [universities, setUniversities] = useState<University[]>([])
  const [verification, setVerification] = useState<Verification[]>([])
  const [profile, setProfile] = useState<PublicProfile | null>(null)
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (view === 'register' && universities.length === 0) {
      api.listUniversities().then(setUniversities).catch(() => setNotice({ kind: 'info', message: 'The campus directory is offline in this preview. You can still inspect the flow once the API is running.' }))
    }
  }, [view, universities.length])

  useEffect(() => {
    if (token && view === 'welcome') setView('verification')
  }, [token, view])

  const go = (next: View) => { setNotice(null); setView(next) }
  const saveToken = (nextToken: string) => { localStorage.setItem(tokenKey, nextToken); setToken(nextToken) }
  const signOut = () => { localStorage.removeItem(tokenKey); setToken(''); setProfile(null); setVerification([]); go('welcome') }

  const loadVerification = async (sessionToken = token) => {
    if (!sessionToken) return
    setLoading(true)
    try { setVerification(await api.verification(sessionToken)); go('verification') }
    catch (error) { setNotice({ kind: 'error', message: error instanceof Error ? error.message : 'Could not load verification status.' }) }
    finally { setLoading(false) }
  }

  const loadProfile = async () => {
    if (!token) return
    setLoading(true)
    try { setProfile(await api.profile(token)); go('profile') }
    catch { go('profile') }
    finally { setLoading(false) }
  }

  return (
    <div className="app-shell">
      <header className="topbar">
        <button className="wordmark" onClick={() => go('welcome')} aria-label="KAMPUZEN home">
          <span className="wordmark-mark" aria-hidden="true">K</span><span>KAMPUZEN</span>
        </button>
        <nav aria-label="Primary navigation">
          {navigation.map((item, index) => <button className={index === 0 ? 'nav-link active' : 'nav-link'} key={item} onClick={() => item === 'Profile' ? loadProfile() : setNotice({ kind: 'info', message: `${item} is sequenced after the identity slice.` })}>{item}</button>)}
        </nav>
        {token ? <button className="profile-button" onClick={signOut}>Sign out</button> : <button className="profile-button" onClick={() => go('register')}>Join campus</button>}
      </header>

      {notice && <div className={`notice ${notice.kind}`} role="status"><span>{notice.message}</span><button onClick={() => setNotice(null)} aria-label="Dismiss message">×</button></div>}

      <main>
        {view === 'welcome' && <Welcome onRegister={() => go('register')} onLogin={() => go('login')} />}
        {view === 'register' && <Register universities={universities} loading={loading} onBack={() => go('welcome')} onComplete={() => go('login')} setNotice={setNotice} setLoading={setLoading} />}
        {view === 'login' && <Login loading={loading} onBack={() => go('welcome')} onLoggedIn={(nextToken) => { saveToken(nextToken); loadVerification(nextToken) }} setNotice={setNotice} setLoading={setLoading} />}
        {view === 'verification' && <VerificationView verification={verification} loading={loading} onRefresh={loadVerification} onCreateProfile={() => go('profile')} onSignOut={signOut} />}
        {view === 'profile' && <ProfileView profile={profile} token={token} loading={loading} onSave={(nextProfile) => setProfile(nextProfile)} onBack={() => go('verification')} setNotice={setNotice} setLoading={setLoading} />}
      </main>

      <footer className="footer"><span>© 2026 KAMPUZEN</span><span>Foundation build · No real student data</span><a href="https://github.com/CollinsAkoja/kampuzen">GitHub ↗</a></footer>
    </div>
  )
}

function Welcome({ onRegister, onLogin }: { onRegister: () => void; onLogin: () => void }) {
  return <section className="hero" aria-labelledby="hero-title">
    <div className="hero-copy"><p className="eyebrow">Phase 1 · verified identity</p><h1 id="hero-title">Your campus,<br /><em>closer.</em></h1><p className="hero-summary">A trusted digital campus for verified communities, private conversations, and the everyday connections that make university feel like home.</p><div className="hero-actions"><button className="button primary" onClick={onRegister}>Join your campus <span>↗</span></button><button className="text-link" onClick={onLogin}>I already have an account <span>→</span></button></div></div>
    <div className="hero-visual" aria-label="KAMPUZEN identity visual"><div className="orbit orbit-one" /><div className="orbit orbit-two" /><div className="connection-node node-one">verified</div><div className="connection-node node-two">your alias</div><div className="connection-node node-three">your campus</div><div className="connection-core"><span>k</span><small>connect<br />with intent</small></div></div>
  </section>
}

function Register({ universities, loading, onBack, onComplete, setNotice, setLoading }: { universities: University[]; loading: boolean; onBack: () => void; onComplete: () => void; setNotice: (notice: Notice) => void; setLoading: (loading: boolean) => void }) {
  const [form, setForm] = useState({ email: '', password: '', legal_name: '', matriculation_reference: '', university_slug: '' })
  const submit = async (event: FormEvent) => { event.preventDefault(); setLoading(true); try { await api.register(form); setNotice({ kind: 'success', message: 'Account created. Sign in to continue your verification.' }); onComplete() } catch (error) { setNotice({ kind: 'error', message: error instanceof Error ? error.message : 'Registration could not be completed.' }) } finally { setLoading(false) } }
  return <section className="flow-layout"><div className="flow-intro"><p className="eyebrow">01 / campus membership</p><h1>Start with<br /><em>belonging.</em></h1><p>Tell us where you study. Your university evidence stays private; your public identity will be yours to shape later.</p><button className="text-link" onClick={onBack}>← Back to welcome</button></div><form className="form-panel" onSubmit={submit}><div className="form-heading"><span className="step-mark">01</span><div><p className="eyebrow">Create your account</p><h2>Choose your campus.</h2></div></div><label>University<select required value={form.university_slug} onChange={event => setForm({ ...form, university_slug: event.target.value })}><option value="">Select your university</option>{universities.map(university => <option key={university.id} value={university.slug}>{university.name}</option>)}</select></label><label>Verified email<input required type="email" placeholder="you@university.edu.ng" value={form.email} onChange={event => setForm({ ...form, email: event.target.value })} /></label><div className="two-column"><label>Legal name<input required placeholder="Your private name" value={form.legal_name} onChange={event => setForm({ ...form, legal_name: event.target.value })} /></label><label>Matriculation reference<input placeholder="Optional for now" value={form.matriculation_reference} onChange={event => setForm({ ...form, matriculation_reference: event.target.value })} /></label></div><label>Password<input required minLength={10} type="password" placeholder="At least 10 characters" value={form.password} onChange={event => setForm({ ...form, password: event.target.value })} /></label><p className="form-note">Your legal name and matriculation reference are private identity fields. They will never appear in public profile responses.</p><button className="button primary full" disabled={loading}>{loading ? 'Creating account…' : 'Create account'} <span>↗</span></button></form></section>
}

function Login({ loading, onBack, onLoggedIn, setNotice, setLoading }: { loading: boolean; onBack: () => void; onLoggedIn: (token: string) => void; setNotice: (notice: Notice) => void; setLoading: (loading: boolean) => void }) {
  const [email, setEmail] = useState(''); const [password, setPassword] = useState('')
  const submit = async (event: FormEvent) => { event.preventDefault(); setLoading(true); try { const response = await api.login({ email, password }); onLoggedIn(response.access_token) } catch (error) { setNotice({ kind: 'error', message: error instanceof Error ? error.message : 'Sign in failed.' }) } finally { setLoading(false) } }
  return <section className="flow-layout compact"><div className="flow-intro"><p className="eyebrow">Return to campus</p><h1>Good to<br /><em>see you.</em></h1><p>Sign in to check your verification status and shape the identity your peers see.</p><button className="text-link" onClick={onBack}>← Back to welcome</button></div><form className="form-panel" onSubmit={submit}><div className="form-heading"><span className="step-mark">↗</span><div><p className="eyebrow">Sign in</p><h2>Continue your journey.</h2></div></div><label>Email<input required type="email" value={email} onChange={event => setEmail(event.target.value)} /></label><label>Password<input required type="password" value={password} onChange={event => setPassword(event.target.value)} /></label><button className="button primary full" disabled={loading}>{loading ? 'Signing in…' : 'Sign in'} <span>↗</span></button></form></section>
}

function VerificationView({ verification, loading, onRefresh, onCreateProfile, onSignOut }: { verification: Verification[]; loading: boolean; onRefresh: () => void; onCreateProfile: () => void; onSignOut: () => void }) {
  const latest = verification[0]
  const status = latest?.status ?? 'pending'
  const copy = {
    ...verificationCopy(status),
    title: status === 'approved' ? <>Your place is<br /><em>confirmed.</em></> : status === 'rejected' ? <>A little more<br /><em>evidence.</em></> : status === 'resubmission_required' ? <>Let’s try<br /><em>again.</em></> : <>Your place is<br /><em>being confirmed.</em></>,
  }
  return <section className="status-layout"><div className="status-heading"><p className="eyebrow">02 / verification</p><h1>{copy.title}</h1><p>Verification is a trust boundary, not a public badge. Your public identity remains yours to shape.</p></div><div className="status-card"><div className="status-line"><span className={`status-dot ${status}`} /><span>{copy.label}</span><span className="status-code">{latest?.method ?? 'manual_review'}</span></div><p>{copy.body}</p><div className="status-actions"><button className="button primary" onClick={onCreateProfile}>Shape my public identity <span>↗</span></button><button className="text-link" onClick={onRefresh} disabled={loading}>{loading ? 'Refreshing…' : 'Refresh status'}</button></div><button className="quiet-action" onClick={onSignOut}>Sign out</button></div></section>
}

function ProfileView({ profile, token, loading, onSave, onBack, setNotice, setLoading }: { profile: PublicProfile | null; token: string; loading: boolean; onSave: (profile: PublicProfile) => void; onBack: () => void; setNotice: (notice: Notice) => void; setLoading: (loading: boolean) => void }) {
  const [section, setSection] = useState<'identity' | 'security'>('identity')
  const [handle, setHandle] = useState(profile?.handle ?? ''); const [bio, setBio] = useState(profile?.bio ?? ''); const [visibility, setVisibility] = useState<PublicProfile['visibility_mode']>(profile?.visibility_mode ?? 'pseudonymous')
  const [sessions, setSessions] = useState<SessionInfo[]>([]); const [recoveryEmail, setRecoveryEmail] = useState(''); const [resetToken, setResetToken] = useState(''); const [newPassword, setNewPassword] = useState(''); const [deletePassword, setDeletePassword] = useState('')
  const submit = async (event: FormEvent) => { event.preventDefault(); setLoading(true); try { const next = profile ? await api.updatePrivacy(token, visibility) : await api.createProfile(token, { handle, bio, visibility_mode: visibility }); onSave(next); setNotice({ kind: 'success', message: 'Your public identity has been saved.' }) } catch (error) { setNotice({ kind: 'error', message: error instanceof Error ? error.message : 'Profile could not be saved.' }) } finally { setLoading(false) } }
  const loadSessions = async () => { setSection('security'); setLoading(true); try { setSessions(await api.sessions(token)) } catch (error) { setNotice({ kind: 'error', message: error instanceof Error ? error.message : 'Could not load your sessions.' }) } finally { setLoading(false) } }
  const revoke = async (id: string) => { setLoading(true); try { await api.revokeSession(token, id); setSessions(await api.sessions(token)); setNotice({ kind: 'success', message: 'Session revoked.' }) } catch (error) { setNotice({ kind: 'error', message: error instanceof Error ? error.message : 'Session could not be revoked.' }) } finally { setLoading(false) } }
  const logoutAll = async () => { setLoading(true); try { await api.logout(token); localStorage.removeItem(tokenKey); window.location.reload() } catch (error) { setNotice({ kind: 'error', message: error instanceof Error ? error.message : 'Sessions could not be signed out.' }) } finally { setLoading(false) } }
  const requestReset = async (event: FormEvent) => { event.preventDefault(); setLoading(true); try { const response = await api.requestPasswordReset(recoveryEmail); setNotice({ kind: 'success', message: response.detail }) } catch (error) { setNotice({ kind: 'error', message: error instanceof Error ? error.message : 'Recovery request failed.' }) } finally { setLoading(false) } }
  const confirmReset = async (event: FormEvent) => { event.preventDefault(); setLoading(true); try { await api.confirmPasswordReset(resetToken, newPassword); setResetToken(''); setNewPassword(''); setNotice({ kind: 'success', message: 'Password updated. All existing sessions were revoked.' }) } catch (error) { setNotice({ kind: 'error', message: error instanceof Error ? error.message : 'Password reset failed.' }) } finally { setLoading(false) } }
  const deleteAccount = async (event: FormEvent) => { event.preventDefault(); if (!window.confirm('Delete your KAMPUZEN account? This revokes sessions and removes private identity details.')) return; setLoading(true); try { await api.deleteAccount(token, deletePassword); localStorage.removeItem(tokenKey); window.location.reload() } catch (error) { setNotice({ kind: 'error', message: error instanceof Error ? error.message : 'Account could not be deleted.' }) } finally { setLoading(false) } }
  return <section className="profile-layout"><div className="profile-intro"><button className="text-link" onClick={onBack}>← Verification status</button><p className="eyebrow">03 / account space</p><h1>{section === 'identity' ? <>Be known<br /><em>by choice.</em></> : <>Keep your<br /><em>boundary.</em></>}</h1><p>{section === 'identity' ? 'Your campus can know you are verified without forcing one public identity on you. Choose the mode that fits the room.' : 'Sessions, recovery, and deletion are account controls—not decoration. You stay in charge of where your account is active.'}</p><div className="profile-switcher"><button className={section === 'identity' ? 'switch active' : 'switch'} onClick={() => setSection('identity')}>Public identity</button><button className={section === 'security' ? 'switch active' : 'switch'} onClick={loadSessions}>Account security</button></div><div className="privacy-callout"><strong>Private stays private.</strong><span>Legal name, matriculation reference, and private email never enter the public profile.</span></div></div>{section === 'identity' ? <form className="form-panel profile-panel" onSubmit={submit}><div className="form-heading"><span className="step-mark">K</span><div><p className="eyebrow">Your public profile</p><h2>{profile ? 'Adjust your presence.' : 'Choose your alias.'}</h2></div></div>{!profile && <label>Alias<input required minLength={3} maxLength={30} placeholder="e.g. campus-learner" value={handle} onChange={event => setHandle(event.target.value)} /><small>Lowercase letters, numbers, hyphens, and underscores.</small></label>}<label>Bio<textarea maxLength={280} placeholder="What are you learning, making, or curious about?" value={bio} onChange={event => setBio(event.target.value)} /></label><fieldset><legend>How should peers see you?</legend>{([['open', 'Open identity', 'Your public profile is openly connected to your campus identity.'], ['pseudonymous', 'Pseudonymous', 'Peers see your alias and the public context you choose.'], ['anonymous', 'Anonymous to peers', 'Peers see your alias without a public identity claim.']] as const).map(([value, title, description]) => <label className={`choice ${visibility === value ? 'selected' : ''}`} key={value}><input type="radio" name="visibility" value={value} checked={visibility === value} onChange={() => setVisibility(value)} /><span><strong>{title}</strong><small>{description}</small></span></label>)}</fieldset><p className="form-note">Anonymous to peers is not absolute untraceability. KAMPUZEN retains the verified account boundary for safety, moderation, and lawful process.</p><button className="button primary full" disabled={loading}>{loading ? 'Saving…' : profile ? 'Save privacy mode' : 'Create public profile'} <span>↗</span></button></form> : <div className="form-panel profile-panel security-panel"><div className="form-heading"><span className="step-mark">↗</span><div><p className="eyebrow">Account security</p><h2>Stay in control.</h2></div></div><div className="security-section"><div className="section-title"><strong>Active sessions</strong><span>{sessions.filter(session => !session.revoked_at).length} active</span></div>{sessions.length === 0 ? <p className="form-note">No active sessions found.</p> : sessions.map(session => <div className="session-row" key={session.id}><div><strong>{session.device_name}</strong><small>{session.revoked_at ? 'Revoked' : `Expires ${new Date(session.expires_at).toLocaleString()}`}</small></div>{!session.revoked_at && <button className="quiet-action" onClick={() => revoke(session.id)} disabled={loading}>Revoke</button>}</div>)}</div><button className="text-link" onClick={logoutAll} disabled={loading}>Sign out all sessions →</button><form className="security-section" onSubmit={requestReset}><div className="section-title"><strong>Password recovery</strong><span>private</span></div><p className="form-note">Request a recovery link without revealing whether an account exists.</p><input required type="email" placeholder="Your account email" value={recoveryEmail} onChange={event => setRecoveryEmail(event.target.value)} /><button className="text-link" disabled={loading}>Request recovery link →</button></form><form className="security-section" onSubmit={confirmReset}><div className="section-title"><strong>Use recovery link</strong><span>30 minutes</span></div><input required placeholder="Recovery token" value={resetToken} onChange={event => setResetToken(event.target.value)} /><input required minLength={10} type="password" placeholder="New password" value={newPassword} onChange={event => setNewPassword(event.target.value)} /><button className="text-link" disabled={loading}>Set new password →</button></form><form className="security-section danger-section" onSubmit={deleteAccount}><div className="section-title"><strong>Delete account</strong><span>irreversible</span></div><p className="form-note">This revokes sessions, deactivates your public alias, and scrubs private identity details while retaining a minimal audit event.</p><input required type="password" placeholder="Current password" value={deletePassword} onChange={event => setDeletePassword(event.target.value)} /><button className="danger-action" disabled={loading}>Delete my account</button></form></div>}</section>
}

createRoot(document.getElementById('root')!).render(<StrictMode><App /></StrictMode>)
