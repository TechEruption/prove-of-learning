import { useState } from 'react';
import { proofAPI } from '../api/client';

function VerifyResult({ result, isVerified }) {
  if (!result) return null;

  return (
    <div style={{ marginTop: 'var(--spacing-lg)' }}>
      <div className={`verify-banner ${!isVerified ? 'error' : ''}`}>
        <span className="verify-icon">
          {isVerified ? '✓' : '✗'}
        </span>
        <div>
          <h3 style={{ margin: 0 }}>
            {isVerified ? 'Proof verified' : 'Verification failed'}
          </h3>
          {!isVerified && (
            <p style={{ fontSize: '13px', marginTop: 'var(--spacing-xs)' }}>
              No matching proof found for this Token ID
            </p>
          )}
        </div>
      </div>

      {isVerified && (
        <div className="card" style={{ marginTop: 'var(--spacing-lg)' }}>
          <div className="grid grid-2" style={{ gap: 'var(--spacing-lg)' }}>
            <div>
              <p style={{ fontSize: '12px', color: 'var(--choco-3)', marginBottom: 'var(--spacing-sm)', fontWeight: '600' }}>
                Learner
              </p>
              <p style={{ fontSize: '13px', fontFamily: 'monospace', wordBreak: 'break-all' }}>
                {result.learner}
              </p>
            </div>
            <div>
              <p style={{ fontSize: '12px', color: 'var(--choco-3)', marginBottom: 'var(--spacing-sm)', fontWeight: '600' }}>
                Skill demonstrated
              </p>
              <p style={{ fontSize: '15px', fontWeight: '700', color: 'var(--amber)' }}>
                {result.skill}
              </p>
            </div>
            <div>
              <p style={{ fontSize: '12px', color: 'var(--choco-3)', marginBottom: 'var(--spacing-sm)', fontWeight: '600' }}>
                Score achieved
              </p>
              <div style={{ display: 'flex', alignItems: 'center', gap: 'var(--spacing-md)' }}>
                <div className="score-ring">
                  {result.score}
                </div>
                <p style={{ fontSize: '12px', color: 'var(--choco-3)' }}>
                  Out of 100<br />
                  Threshold: 70%
                </p>
              </div>
            </div>
            <div>
              <p style={{ fontSize: '12px', color: 'var(--choco-3)', marginBottom: 'var(--spacing-sm)', fontWeight: '600' }}>
                Minted on
              </p>
              <p style={{ fontSize: '13px', color: 'var(--choco)' }}>
                {new Date(result.timestamp * 1000).toLocaleString()}
              </p>
            </div>
          </div>

          <hr style={{ borderColor: 'var(--cream-3)', margin: 'var(--spacing-lg) 0' }} />

          <div>
            <p style={{ fontSize: '12px', color: 'var(--choco-3)', marginBottom: 'var(--spacing-sm)', fontWeight: '600' }}>
              On-chain transaction
            </p>
            <a
              href={`https://mumbai.polygonscan.com/tx/${result.tx_hash}`}
              target="_blank"
              rel="noopener noreferrer"
              style={{
                display: 'inline-flex',
                alignItems: 'center',
                gap: 'var(--spacing-sm)',
                color: 'var(--amber)',
                fontWeight: '600',
                fontSize: '13px',
              }}
            >
              View on Polygon Mumbai →
            </a>
          </div>

          <div style={{ marginTop: 'var(--spacing-md)', padding: 'var(--spacing-md)', background: 'var(--cream-2)', borderRadius: 'var(--radius-md)', border: '1px solid var(--border)' }}>
            <p style={{ fontSize: '11px', color: 'var(--choco-3)', marginBottom: 'var(--spacing-xs)', wordBreak: 'break-all' }}>
              Proof hash: <code style={{ fontSize: '10px' }}>{result.proof_hash}</code>
            </p>
          </div>
        </div>
      )}
    </div>
  );
}

export default function Verify() {
  const [tokenId, setTokenId] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [isVerified, setIsVerified] = useState(false);

  const handleVerify = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    setResult(null);
    setIsVerified(false);

    try {
      const res = await proofAPI.get(parseInt(tokenId));
      setResult(res.data);
      setIsVerified(res.data.verified);
    } catch (err) {
      setError(err.response?.data?.detail || 'Proof not found');
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="page">
      <div className="container" style={{ maxWidth: '560px', margin: '0 auto' }}>
        <div style={{ textAlign: 'center', marginBottom: 'var(--spacing-xl)' }}>
          <h1>Verify a proof</h1>
          <p style={{ color: 'var(--choco-3)', marginTop: 'var(--spacing-md)' }}>
            Enter a Token ID to verify a learner's proof of skill. This is public and requires no account.
          </p>
        </div>

        <form onSubmit={handleVerify} className="card" style={{ marginBottom: 'var(--spacing-xl)' }}>
          <div style={{ marginBottom: 'var(--spacing-lg)' }}>
            <label style={{ display: 'block', marginBottom: 'var(--spacing-sm)', fontWeight: '600' }}>
              Token ID
            </label>
            <input
              type="number"
              value={tokenId}
              onChange={(e) => setTokenId(e.target.value)}
              placeholder="e.g. 42"
              required
              disabled={loading}
              min="0"
            />
            <p style={{ fontSize: '12px', color: 'var(--choco-3)', marginTop: 'var(--spacing-sm)' }}>
              The NFT Token ID from Polygon Mumbai testnet
            </p>
          </div>

          {error && <div className="alert alert-error">{error}</div>}

          <button
            type="submit"
            disabled={loading || !tokenId}
            className="btn btn-primary btn-full"
          >
            {loading ? (
              <div style={{ display: 'flex', gap: 'var(--spacing-sm)', alignItems: 'center', justifyContent: 'center' }}>
                <div className="spinner" style={{ width: '16px', height: '16px', borderWidth: '2px' }}></div>
                Verifying...
              </div>
            ) : (
              'Verify proof'
            )}
          </button>
        </form>

        <VerifyResult result={result} isVerified={isVerified} />
      </div>
    </main>
  );
}
