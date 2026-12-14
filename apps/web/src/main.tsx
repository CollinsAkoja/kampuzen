import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './styles.css'

const navigation = ['Home', 'Chats', 'Communities', 'CampusConnect', 'VaultDrop', 'Profile']

function App() {
  return (
    <div className="app-shell">
      <header className="topbar">
        <a className="wordmark" href="#home" aria-label="KAMPUZEN home">
          <span className="wordmark-mark" aria-hidden="true">K</span>
          <span>KAMPUZEN</span>
        </a>
        <nav aria-label="Primary navigation">
          {navigation.map((item, index) => (
            <a className={index === 0 ? 'nav-link active' : 'nav-link'} href={`#${item.toLowerCase()}`} key={item}>
              {item}
            </a>
          ))}
        </nav>
        <button className="profile-button" type="button">Join campus</button>
      </header>

      <main id="home">
        <section className="hero" aria-labelledby="hero-title">
          <div className="hero-copy">
            <p className="eyebrow">Phase 0 · foundation build</p>
            <h1 id="hero-title">Your campus,<br /><em>closer.</em></h1>
            <p className="hero-summary">A trusted digital campus for verified communities, private conversations, and the everyday connections that make university feel like home.</p>
            <div className="hero-actions">
              <button className="button primary" type="button">Explore the campus <span aria-hidden="true">↗</span></button>
              <a className="text-link" href="#architecture">See how it works <span aria-hidden="true">↓</span></a>
            </div>
          </div>
          <div className="hero-visual" aria-label="KAMPUZEN campus connection visual">
            <div className="orbit orbit-one" />
            <div className="orbit orbit-two" />
            <div className="connection-node node-one">verified</div>
            <div className="connection-node node-two">communities</div>
            <div className="connection-node node-three">your alias</div>
            <div className="connection-core"><span>k</span><small>connect<br />with intent</small></div>
          </div>
        </section>

        <section className="principles" id="architecture" aria-labelledby="principles-title">
          <div>
            <p className="eyebrow">What we are building</p>
            <h2 id="principles-title">A campus layer<br />you can trust.</h2>
          </div>
          <div className="principle-grid">
            <article><span className="index">01</span><h3>Verified, not exposed</h3><p>Campus membership can be verified while your public identity stays yours to control.</p></article>
            <article><span className="index">02</span><h3>Useful at low bandwidth</h3><p>Core conversations and campus information should work when the network does not.</p></article>
            <article><span className="index">03</span><h3>Built in public</h3><p>The foundation, decisions, and progress live in this public repository as we move.</p></article>
          </div>
        </section>
      </main>

      <footer className="footer"><span>© 2026 KAMPUZEN</span><span>Foundation build · Not for real student data</span><a href="https://github.com/CollinsAkoja/kampuzen">GitHub ↗</a></footer>
    </div>
  )
}

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
