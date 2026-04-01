import { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { challengeAPI, submissionAPI } from '../api/client';

function SubmissionResult({ submission, onReset }) {
  const passed = submission.passed;

  return (
    <div style={{ marginTop: 'var(--spacing-lg)' }}>
      <div className="card" style={{ background: passed ? 'var(--green-bg)' : 'var(--red-bg)', border: `1px solid ${passed ? '#A8D5BE' : '#D4A8A8'}` }}>
        <div style={{ display: 'flex', gap: 'var(--spacing-lg)', alignItems: 'flex-start' }}>
          <div className={`score-ring ${!passed ? 'failed' : ''}`}>
            {submission.score}
          </div>
          <div style={{ flex: 1 }}>
            <h3 style={{ color: passed ? 'var(--green)' : 'var(--red)', marginBottom: 'var(--spacing-sm)' }}>
              {passed ? '✓ Passed!' : '✗ Not yet'}
            </h3>
            <p style={{ color: 'var(--choco-3)', marginBottom: 'var(--spacing-md)', fontSize: '14px' }}>
              Score: <strong>{submission.score} / 100</strong> (Pass: 70+)
            </p>
            <p style={{ color: passed ? 'var(--green)' : 'var(--red)', fontStyle: 'italic', marginBottom: 'var(--spacing-md)' }}>
              "{submission.feedback}"
            </p>

            {submission.strengths && (
              <div style={{ marginBottom: 'var(--spacing-md)' }}>
                <p style={{ fontSize: '12px', fontWeight: '600', color: 'var(--choco-3)', marginBottom: 'var(--spacing-sm)' }}>Strengths:</p>
                <div style={{ display: 'flex', gap: 'var(--spacing-sm)', flexWrap: 'wrap' }}>
                  {JSON.parse(submission.strengths).map((s, i) => (
                    <span key={i} className="pill pill-green">{s}</span>
                  ))}
                </div>
              </div>
            )}

            {submission.improvements && (
              <div>
                <p style={{ fontSize: '12px', fontWeight: '600', color: 'var(--choco-3)', marginBottom: 'var(--spacing-sm)' }}>Areas to improve:</p>
                <div style={{ display: 'flex', gap: 'var(--spacing-sm)', flexWrap: 'wrap' }}>
                  {JSON.parse(submission.improvements).map((imp, i) => (
                    <span key={i} className="pill pill-amber">{imp}</span>
                  ))}
                </div>
              </div>
            )}

            {passed && submission.token_id && (
              <div style={{ marginTop: 'var(--spacing-lg)', padding: 'var(--spacing-md)', background: '#fff', borderRadius: 'var(--radius-md)', border: '1px solid var(--border)' }}>
                <p style={{ fontSize: '12px', color: 'var(--green)', fontWeight: '600', marginBottom: 'var(--spacing-sm)' }}>
                  ✓ NFT Minted
                </p>
                <p style={{ fontSize: '13px', color: 'var(--choco-2)' }}>
                  Token ID: <span style={{ fontWeight: '700' }}>#{submission.token_id}</span>
                </p>
                <p style={{ fontSize: '12px', color: 'var(--choco-3)', marginTop: 'var(--spacing-xs)' }}>
                  Your proof is verified on Polygon Mumbai blockchain
                </p>
              </div>
            )}
          </div>
        </div>
      </div>

      <div style={{ display: 'flex', gap: 'var(--spacing-md)', marginTop: 'var(--spacing-lg)' }}>
        {!passed && (
          <button onClick={onReset} className="btn btn-outline">
            Try again
          </button>
        )}
        {passed && submission.token_id && (
          <a
            href={`https://mumbai.polygonscan.com/nft/${submission.token_id}`}
            target="_blank"
            rel="noopener noreferrer"
            className="btn btn-primary"
          >
            View on Polygon →
          </a>
        )}
      </div>
    </div>
  );
}

export default function ChallengeDetail() {
  const { id } = useParams();
  const [challenge, setChallenge] = useState(null);
  const [answer, setAnswer] = useState('');
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState('');
  const [submission, setSubmission] = useState(null);

  useEffect(() => {
    loadChallenge();
  }, [id]);

  const loadChallenge = async () => {
    try {
      const res = await challengeAPI.get(id);
      setChallenge(res.data);
      setError('');
    } catch (err) {
      setError('Failed to load challenge');
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setSubmitting(true);
    setError('');

    try {
      const res = await submissionAPI.submit({
        challenge_id: parseInt(id),
        answer_text: answer,
      });
      setSubmission(res.data);
      setAnswer('');
    } catch (err) {
      setError(err.response?.data?.detail || 'Submission failed');
    } finally {
      setSubmitting(false);
    }
  };

  if (loading) {
    return (
      <main className="page">
        <div className="loading-container">
          <div className="spinner"></div>
          Loading challenge...
        </div>
      </main>
    );
  }

  if (!challenge) {
    return <main className="page"><div className="alert alert-error">Challenge not found</div></main>;
  }

  const skillClass = `pill-${challenge.skill_type.toLowerCase()}`;
  const diffClass = `pill-${challenge.difficulty.toLowerCase()}`;

  return (
    <main className="page">
      <div className="container">
        <div className="grid-cols-2">
          {/* Left column */}
          <div>
            <div style={{ marginBottom: 'var(--spacing-lg)' }}>
              <div style={{ display: 'flex', gap: 'var(--spacing-sm)', marginBottom: 'var(--spacing-md)' }}>
                <span className={`pill ${skillClass}`}>{challenge.skill_type}</span>
                <span className={`pill ${diffClass}`}>{challenge.difficulty}</span>
              </div>
              <h1 style={{ marginBottom: 'var(--spacing-md)' }}>{challenge.title}</h1>
              <p style={{ fontSize: '15px', color: 'var(--choco-2)', lineHeight: '1.7' }}>
                {challenge.description}
              </p>
            </div>

            {/* Rubric */}
            <details
              style={{
                marginBottom: 'var(--spacing-lg)',
                border: '1px solid var(--border)',
                borderRadius: 'var(--radius-md)',
                padding: 'var(--spacing-md)',
              }}
            >
              <summary style={{ cursor: 'pointer', fontWeight: '600', color: 'var(--choco)' }}>
                How you'll be scored
              </summary>
              <p style={{ marginTop: 'var(--spacing-md)', fontSize: '13px', color: 'var(--choco-3)', whiteSpace: 'pre-wrap' }}>
                {challenge.rubric}
              </p>
            </details>

            {!submission ? (
              <form onSubmit={handleSubmit}>
                {error && <div className="alert alert-error">{error}</div>}

                <div style={{ marginBottom: 'var(--spacing-lg)' }}>
                  <label style={{ display: 'block', marginBottom: 'var(--spacing-sm)', fontWeight: '600' }}>
                    Your answer
                  </label>
                  <textarea
                    value={answer}
                    onChange={(e) => setAnswer(e.target.value)}
                    placeholder="Write your solution here. Show your working and explain your thinking."
                    required
                    disabled={submitting}
                    style={{ minHeight: '240px' }}
                  />
                </div>

                <button
                  type="submit"
                  disabled={submitting || !answer.trim()}
                  className="btn btn-amber btn-full"
                >
                  {submitting ? (
                    <div style={{ display: 'flex', gap: 'var(--spacing-sm)', alignItems: 'center' }}>
                      <div className="spinner" style={{ width: '16px', height: '16px', borderWidth: '2px' }}></div>
                      AI is evaluating...
                    </div>
                  ) : (
                    'Submit for AI evaluation'
                  )}
                </button>
              </form>
            ) : (
              <SubmissionResult submission={submission} onReset={() => setSubmission(null)} />
            )}
          </div>

          {/* Right sidebar */}
          <div style={{ paddingLeft: 'var(--spacing-lg)' }}>
            <div className="card" style={{ background: 'var(--cream-2)', marginBottom: 'var(--spacing-lg)' }}>
              <h4 style={{ marginBottom: 'var(--spacing-md)' }}>Time available</h4>
              <p style={{ fontSize: '32px', fontWeight: '700', color: 'var(--amber)', marginBottom: 'var(--spacing-sm)' }}>
                {challenge.time_limit_minutes} min
              </p>
              <p style={{ fontSize: '12px', color: 'var(--choco-3)' }}>
                No time pressure on PoL — take as long as you need to do your best work.
              </p>
            </div>

            <div className="card" style={{ marginBottom: 'var(--spacing-lg)' }}>
              <h4 style={{ marginBottom: 'var(--spacing-md)' }}>Passing score</h4>
              <p style={{ fontSize: '32px', fontWeight: '700', color: 'var(--green)', marginBottom: 'var(--spacing-md)' }}>
                {challenge.passing_score}%
              </p>
              <p style={{ fontSize: '12px', color: 'var(--choco-3)' }}>
                Score {challenge.passing_score} or above to mint your proof NFT.
              </p>
            </div>

            <div style={{ background: 'var(--cream-2)', padding: 'var(--spacing-lg)', borderRadius: 'var(--radius-md)' }}>
              <h4 style={{ marginBottom: 'var(--spacing-md)' }}>💡 Tips</h4>
              <ul style={{ listStyle: 'none', fontSize: '13px', color: 'var(--choco-3)', lineHeight: '1.8' }}>
                <li>✓ Think out loud</li>
                <li>✓ Show your working</li>
                <li>✓ Mention edge cases</li>
                <li>✓ Explain trade-offs</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </main>
  );
}
