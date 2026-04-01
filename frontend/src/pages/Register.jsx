import { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

export default function Register() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [wallet, setWallet] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const { register } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      await register(email, password, wallet || null);
      navigate('/challenges');
    } catch (err) {
      setError(err.response?.data?.detail || 'Registration failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="page" style={{ display: 'flex', justifyContent: 'center', alignItems: 'center' }}>
      <form onSubmit={handleSubmit} className="card" style={{ maxWidth: '420px', width: '100%' }}>
        <div style={{ textAlign: 'center', marginBottom: 'var(--spacing-lg)' }}>
          <h2>Sign up</h2>
          <p style={{ fontSize: '14px', color: 'var(--choco-3)', marginTop: 'var(--spacing-sm)' }}>
            Join PoL Protocol and start proving your skills
          </p>
        </div>

        {error && (
          <div className="alert alert-error">
            {error}
          </div>
        )}

        <div style={{ marginBottom: 'var(--spacing-md)' }}>
          <label style={{ display: 'block', marginBottom: 'var(--spacing-sm)', fontWeight: '500' }}>
            Email
          </label>
          <input
            type="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            placeholder="you@example.com"
            required
          />
        </div>

        <div style={{ marginBottom: 'var(--spacing-md)' }}>
          <label style={{ display: 'block', marginBottom: 'var(--spacing-sm)', fontWeight: '500' }}>
            Password
          </label>
          <input
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            placeholder="••••••••"
            required
          />
        </div>

        <div style={{ marginBottom: 'var(--spacing-lg)' }}>
          <label style={{ display: 'block', marginBottom: 'var(--spacing-sm)', fontWeight: '500' }}>
            Wallet address (optional)
          </label>
          <input
            type="text"
            value={wallet}
            onChange={(e) => setWallet(e.target.value)}
            placeholder="0x... (can add later)"
          />
          <p style={{ fontSize: '12px', color: 'var(--choco-3)', marginTop: 'var(--spacing-xs)' }}>
            Your NFT proofs will be minted to this address. Leave blank to add later.
          </p>
        </div>

        <button
          type="submit"
          disabled={loading}
          className="btn btn-primary btn-full"
          style={{ marginBottom: 'var(--spacing-lg)' }}
        >
          {loading ? 'Signing up...' : 'Sign up'}
        </button>

        <p style={{ textAlign: 'center', fontSize: '14px', color: 'var(--choco-3)' }}>
          Already have an account?{' '}
          <Link to="/login" style={{ color: 'var(--amber)', fontWeight: '600' }}>
            Log in
          </Link>
        </p>
      </form>
    </main>
  );
}
