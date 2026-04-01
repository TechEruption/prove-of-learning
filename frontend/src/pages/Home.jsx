import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

export default function Home() {
  const { user } = useAuth();

  return (
    <main className="page">
      {/* Hero Section */}
      <section style={{ background: 'var(--cream)', padding: 'var(--spacing-xl) var(--spacing-lg)', textAlign: 'center', marginBottom: 'var(--spacing-xl)' }}>
        <div className="container">
          <h1 style={{ marginBottom: 'var(--spacing-md)', fontSize: '38px' }}>
            Prove what you know.
          </h1>
          <p style={{ fontSize: '17px', color: 'var(--choco-2)', marginBottom: 'var(--spacing-lg)', maxWidth: '600px', margin: '0 auto var(--spacing-lg)' }}>
            Complete real challenges. Get AI-evaluated. Mint verifiable on-chain proof of your skills.
          </p>
          <div style={{ display: 'flex', gap: 'var(--spacing-md)', justifyContent: 'center', flexWrap: 'wrap' }}>
            <Link to="/challenges" className="btn btn-primary">
              Start a challenge →
            </Link>
            <Link to="/verify" className="btn btn-outline">
              Verify a proof
            </Link>
          </div>
        </div>
      </section>

      {/* How It Works */}
      <section style={{ paddingBottom: 'var(--spacing-xl)' }}>
        <div className="container">
          <h2 style={{ textAlign: 'center', marginBottom: 'var(--spacing-lg)' }}>How it works</h2>
          <div className="grid grid-3" style={{ marginBottom: 'var(--spacing-xl)' }}>
            <div className="card">
              <div style={{ fontSize: '32px', marginBottom: 'var(--spacing-md)' }}>✏️</div>
              <h3>Take a challenge</h3>
              <p style={{ fontSize: '14px', color: 'var(--choco-3)' }}>
                Choose a skill challenge that matches your level and demonstrate your knowledge in real-time.
              </p>
            </div>
            <div className="card">
              <div style={{ fontSize: '32px', marginBottom: 'var(--spacing-md)' }}>🤖</div>
              <h3>AI evaluates</h3>
              <p style={{ fontSize: '14px', color: 'var(--choco-3)' }}>
                Your response is graded fairly by Claude AI using a detailed rubric, not by certificates.
              </p>
            </div>
            <div className="card">
              <div style={{ fontSize: '32px', marginBottom: 'var(--spacing-md)' }}>🏆</div>
              <h3>Mint your proof</h3>
              <p style={{ fontSize: '14px', color: 'var(--choco-3)' }}>
                Pass the challenge and mint an NFT — verifiable on-chain proof of your skill.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Why PoL */}
      <section style={{ background: 'var(--cream-2)', padding: 'var(--spacing-xl) var(--spacing-lg)', marginBottom: 'var(--spacing-xl)' }}>
        <div className="container">
          <h2 style={{ textAlign: 'center', marginBottom: 'var(--spacing-lg)' }}>Why PoL?</h2>
          <div className="grid grid-3">
            <div className="card">
              <h3 style={{ marginBottom: 'var(--spacing-md)' }}>Unforgeable</h3>
              <p style={{ fontSize: '14px', color: 'var(--choco-3)' }}>
                Your proof is cryptographically signed and stored on Polygon blockchain. It can't be faked or revoked.
              </p>
            </div>
            <div className="card">
              <h3 style={{ marginBottom: 'var(--spacing-md)' }}>AI-graded</h3>
              <p style={{ fontSize: '14px', color: 'var(--choco-3)' }}>
                No shortcuts. Claude AI evaluates your actual work against clear rubrics. You must demonstrate real skill.
              </p>
            </div>
            <div className="card">
              <h3 style={{ marginBottom: 'var(--spacing-md)' }}>On-chain record</h3>
              <p style={{ fontSize: '14px', color: 'var(--choco-3)' }}>
                Your skills live on the blockchain. Public, verifiable, and portable to any platform that accepts it.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section style={{ textAlign: 'center', paddingBottom: 'var(--spacing-xl)' }}>
        <div className="container">
          <h2 style={{ marginBottom: 'var(--spacing-lg)' }}>Ready to prove your skills?</h2>
          <Link to="/challenges" className="btn btn-primary btn-lg">
            View all challenges →
          </Link>
        </div>
      </section>
    </main>
  );
}
