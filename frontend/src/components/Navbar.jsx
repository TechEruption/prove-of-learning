import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

export default function Navbar() {
  const { user, logout } = useAuth();

  return (
    <nav className="navbar">
      <Link to="/" className="navbar-brand">
        PoL Protocol
      </Link>

      <ul className="navbar-nav" style={{ flex: 1, marginLeft: '48px' }}>
        <li>
          <Link to="/challenges" className="nav-link">
            Challenges
          </Link>
        </li>
        {user && (
          <li>
            <Link to="/dashboard" className="nav-link">
              Dashboard
            </Link>
          </li>
        )}
        <li>
          <Link to="/verify" className="nav-link">
            Verify
          </Link>
        </li>
      </ul>

      <div className="nav-user">
        {user ? (
          <>
            <span style={{ fontSize: '13px' }}>{user.email}</span>
            <button
              onClick={logout}
              style={{
                background: 'rgba(255, 255, 255, 0.1)',
                border: '1px solid rgba(255, 255, 255, 0.2)',
                color: 'var(--cream)',
                padding: '6px 14px',
                borderRadius: 'var(--radius-md)',
                cursor: 'pointer',
                fontSize: '13px',
              }}
            >
              Log out
            </button>
          </>
        ) : (
          <>
            <Link to="/login" className="nav-link" style={{ color: 'var(--cream)' }}>
              Login
            </Link>
            <Link to="/register" className="nav-link" style={{ color: 'var(--cream)' }}>
              Register
            </Link>
          </>
        )}
      </div>
    </nav>
  );
}
