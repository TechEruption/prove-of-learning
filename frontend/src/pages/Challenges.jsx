import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { challengeAPI } from '../api/client';

function ChallengeCard({ challenge }) {
  const skillClass = `pill-${challenge.skill_type.toLowerCase()}`;
  const diffClass = `pill-${challenge.difficulty.toLowerCase()}`;

  return (
    <Link to={`/challenges/${challenge.id}`} style={{ textDecoration: 'none' }}>
      <div className="card" style={{ height: '100%', display: 'flex', flexDirection: 'column' }}>
        <div className="flex-between" style={{ marginBottom: 'var(--spacing-md)' }}>
          <span className={`pill ${skillClass}`}>{challenge.skill_type}</span>
          <span className={`pill ${diffClass}`}>{challenge.difficulty}</span>
        </div>
        <h3 style={{ marginBottom: 'var(--spacing-sm)' }}>{challenge.title}</h3>
        <p
          style={{
            fontSize: '14px',
            color: 'var(--choco-3)',
            marginBottom: 'var(--spacing-md)',
            flex: 1,
            display: '-webkit-box',
            WebkitLineClamp: '2',
            WebkitBoxOrient: 'vertical',
            overflow: 'hidden',
          }}
        >
          {challenge.description}
        </p>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: 'auto', paddingTop: 'var(--spacing-md)', borderTop: '1px solid var(--cream-3)' }}>
          <span style={{ fontSize: '13px', color: 'var(--choco-3)' }}>
            Pass: {challenge.passing_score}%
          </span>
          <span style={{ color: 'var(--amber)', fontWeight: '600', fontSize: '13px' }}>Start →</span>
        </div>
      </div>
    </Link>
  );
}

export default function Challenges() {
  const [challenges, setChallenges] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [filter, setFilter] = useState('');

  useEffect(() => {
    loadChallenges();
  }, []);

  const loadChallenges = async () => {
    try {
      const res = await challengeAPI.list();
      setChallenges(res.data);
    } catch (err) {
      setError('Failed to load challenges');
    } finally {
      setLoading(false);
    }
  };

  const filteredChallenges = filter
    ? challenges.filter(c => c.skill_type.toLowerCase() === filter.toLowerCase())
    : challenges;

  const skillTypes = ['All', 'DSA', 'Backend', 'Math', 'Writing'];

  return (
    <main className="page">
      <div className="container">
        <h1 style={{ marginBottom: 'var(--spacing-md)' }}>Challenges</h1>
        <p style={{ color: 'var(--choco-3)', marginBottom: 'var(--spacing-lg)' }}>
          Pick a challenge that matches your skill level and prove your knowledge
        </p>

        {error && <div className="alert alert-error">{error}</div>}

        <div style={{ display: 'flex', gap: 'var(--spacing-sm)', marginBottom: 'var(--spacing-lg)', flexWrap: 'wrap' }}>
          {skillTypes.map(type => (
            <button
              key={type}
              onClick={() => setFilter(type === 'All' ? '' : type)}
              className={`pill ${filter === (type === 'All' ? '' : type) ? 'pill-dsa' : ''}`}
              style={{
                cursor: 'pointer',
                padding: '8px 16px',
                border: filter === (type === 'All' ? '' : type) ? 'none' : '1px solid var(--border)',
                background: filter === (type === 'All' ? '' : type) ? 'var(--amber)' : 'transparent',
                color: filter === (type === 'All' ? '' : type) ? '#fff' : 'var(--choco)',
              }}
            >
              {type}
            </button>
          ))}
        </div>

        {loading ? (
          <div className="loading-container">
            <div className="spinner"></div>
            Loading challenges...
          </div>
        ) : filteredChallenges.length === 0 ? (
          <div style={{ textAlign: 'center', color: 'var(--choco-3)', padding: 'var(--spacing-xl)' }}>
            No challenges found in this category
          </div>
        ) : (
          <div className="grid grid-3">
            {filteredChallenges.map(challenge => (
              <ChallengeCard key={challenge.id} challenge={challenge} />
            ))}
          </div>
        )}
      </div>
    </main>
  );
}
