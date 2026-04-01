import { useEffect, useState } from 'react';
import { submissionAPI } from '../api/client';
import { useAuth } from '../context/AuthContext';

function ProofBadge({ submission }) {
  if (!submission.token_id) return null;

  return (
    <div className="nft-card">
      <span className="nft-badge">Verified on-chain</span>
      <h3 style={{ color: 'var(--cream)', marginBottom: 'var(--spacing-sm)' }}>
        {submission.challenge}
      </h3>
      <p style={{ color: 'rgba(250, 247, 242, 0.7)', fontSize: '12px', marginBottom: 'var(--spacing-md)' }}>
        Score · {submission.score}/100 · {new Date(submission.submitted_at).toLocaleDateString()}
      </p>
      <hr style={{ borderColor: 'rgba(212, 130, 26, 0.2)', margin: 'var(--spacing-md) 0' }} />
      <p style={{ fontSize: '11px', color: 'rgba(250, 247, 242, 0.5)', marginBottom: 'var(--spacing-sm)', wordBreak: 'break-all' }}>
        {submission.proof_hash?.substring(0, 20)}...
      </p>
      <p style={{ fontSize: '12px', color: 'var(--amber)', marginBottom: 'var(--spacing-md)' }}>
        Token ID: <strong>#{submission.token_id}</strong>
      </p>
      <a
        href={`https://mumbai.polygonscan.com/nft/${submission.token_id}`}
        target="_blank"
        rel="noopener noreferrer"
        className="btn btn-amber btn-small btn-full"
      >
        View on Mumbai →
      </a>
    </div>
  );
}

export default function Dashboard() {
  const { user } = useAuth();
  const [submissions, setSubmissions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    loadSubmissions();
  }, []);

  const loadSubmissions = async () => {
    try {
      const res = await submissionAPI.mySubmissions();
      setSubmissions(res.data);
    } catch (err) {
      setError('Failed to load submissions');
    } finally {
      setLoading(false);
    }
  };

  const passed = submissions.filter(s => s.passed).length;
  const minted = submissions.filter(s => s.token_id).length;
  const highest = submissions.length > 0 ? Math.max(...submissions.map(s => s.score || 0)) : 0;

  const proofs = submissions.filter(s => s.token_id);

  if (loading) {
    return (
      <main className="page">
        <div className="loading-container">
          <div className="spinner"></div>
          Loading...
        </div>
      </main>
    );
  }

  return (
    <main className="page">
      <div className="container">
        <div style={{ marginBottom: 'var(--spacing-lg)' }}>
          <h1>Welcome back, {user?.email}</h1>
          <p style={{ color: 'var(--choco-3)', marginTop: 'var(--spacing-sm)' }}>
            Here's your learning progress and proof record
          </p>
        </div>

        {/* Stats */}
        <div className="grid grid-3" style={{ marginBottom: 'var(--spacing-xl)' }}>
          <div className="card">
            <p style={{ fontSize: '12px', color: 'var(--choco-3)', fontWeight: '600', marginBottom: 'var(--spacing-sm)' }}>
              Challenges passed
            </p>
            <p style={{ fontSize: '32px', fontWeight: '700', color: 'var(--green)' }}>
              {passed}
            </p>
            <p style={{ fontSize: '12px', color: 'var(--choco-3)', marginTop: 'var(--spacing-sm)' }}>
              Out of {submissions.length} total
            </p>
          </div>
          <div className="card">
            <p style={{ fontSize: '12px', color: 'var(--choco-3)', fontWeight: '600', marginBottom: 'var(--spacing-sm)' }}>
              Highest score
            </p>
            <p style={{ fontSize: '32px', fontWeight: '700', color: 'var(--amber)' }}>
              {highest}%
            </p>
          </div>
          <div className="card">
            <p style={{ fontSize: '12px', color: 'var(--choco-3)', fontWeight: '600', marginBottom: 'var(--spacing-sm)' }}>
              NFTs minted
            </p>
            <p style={{ fontSize: '32px', fontWeight: '700', color: 'var(--choco)' }}>
              {minted}
            </p>
          </div>
        </div>

        {/* My proofs */}
        {proofs.length > 0 && (
          <section style={{ marginBottom: 'var(--spacing-xl)' }}>
            <h2 style={{ marginBottom: 'var(--spacing-lg)' }}>My proofs</h2>
            <div className="grid grid-3">
              {proofs.map(proof => (
                <ProofBadge key={proof.id} submission={proof} />
              ))}
            </div>
          </section>
        )}

        {/* All submissions table */}
        <section>
          <h2 style={{ marginBottom: 'var(--spacing-lg)' }}>All submissions</h2>
          {submissions.length === 0 ? (
            <div style={{ textAlign: 'center', padding: 'var(--spacing-xl)', color: 'var(--choco-3)' }}>
              <p style={{ marginBottom: 'var(--spacing-md)' }}>No submissions yet</p>
              <a href="/challenges" className="btn btn-primary">
                Start your first challenge →
              </a>
            </div>
          ) : (
            <div className="card" style={{ overflowX: 'auto' }}>
              <table style={{ width: '100%', borderCollapse: 'collapse' }}>
                <thead>
                  <tr style={{ borderBottom: '2px solid var(--cream-3)' }}>
                    <th style={{ textAlign: 'left', padding: 'var(--spacing-md)', fontWeight: '600', color: 'var(--choco)' }}>
                      Challenge
                    </th>
                    <th style={{ textAlign: 'center', padding: 'var(--spacing-md)', fontWeight: '600', color: 'var(--choco)' }}>
                      Score
                    </th>
                    <th style={{ textAlign: 'center', padding: 'var(--spacing-md)', fontWeight: '600', color: 'var(--choco)' }}>
                      Status
                    </th>
                    <th style={{ textAlign: 'center', padding: 'var(--spacing-md)', fontWeight: '600', color: 'var(--choco)' }}>
                      Date
                    </th>
                  </tr>
                </thead>
                <tbody>
                  {submissions.map((sub, i) => (
                    <tr
                      key={sub.id}
                      style={{
                        borderBottom: i < submissions.length - 1 ? '1px solid var(--cream-3)' : 'none',
                      }}
                    >
                      <td style={{ padding: 'var(--spacing-md)', color: 'var(--choco-2)' }}>
                        {sub.challenge ?? 'Challenge'}
                      </td>
                      <td style={{ padding: 'var(--spacing-md)', textAlign: 'center', fontWeight: '700', color: 'var(--amber)' }}>
                        {sub.score}/100
                      </td>
                      <td style={{ padding: 'var(--spacing-md)', textAlign: 'center' }}>
                        <span className={`pill ${sub.passed ? 'pill-green' : 'pill-red'}`}>
                          {sub.passed ? '✓ Passed' : '✗ Failed'}
                        </span>
                      </td>
                      <td style={{ padding: 'var(--spacing-md)', textAlign: 'center', fontSize: '13px', color: 'var(--choco-3)' }}>
                        {new Date(sub.submitted_at).toLocaleDateString()}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </section>
      </div>
    </main>
  );
}
