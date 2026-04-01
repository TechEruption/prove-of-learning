# Frontend Setup Guide (Phase 4)

## Installation

```bash
cd frontend
npm install
npm run dev
```

Server will start on `http://localhost:3000`

## Environment Variables

Create `.env`:
```env
VITE_API_URL=http://localhost:8000
```

## Build for Production

```bash
npm run build
npm run preview
```

## Design System

This frontend uses a custom CSS design system with:
- **Cream** background (#FAF7F2)
- **Chocolate** primary (#3B1F0E)
- **Amber** accents (#D4821A)
- **Green** for verified states
- **Red** for failed states

All styles are in `src/styles/global.css`. No Tailwind needed.

## Pages

- `/` — Landing page
- `/challenges` — Browse challenges
- `/challenges/:id` — Take a challenge
- `/dashboard` — User's proofs & submission history
- `/verify` — Public proof verifier
- `/login` — Login page
- `/register` — Registration page

## Key Components

- `Navbar` — Navigation with auth state
- `AuthContext` — JWT token & user state management
- `api/client.js` — All API calls with Axios interceptors

## Testing

1. Start backend: `cd backend && python main.py`
2. Start frontend: `cd frontend && npm run dev`
3. Register → attempt challenge → view proof on dashboard → verify with token ID

## Troubleshooting

**CORS errors?**
- Check backend has CORS middleware enabled
- Backend should be running on http://localhost:8000

**"API connection failed"?**
- Verify backend is running: `curl http://localhost:8000/health`
- Check VITE_API_URL in .env is correct

**Styling looks broken?**
- Clear browser cache (Ctrl+Shift+Delete)
- Check `src/styles/global.css` is imported in `main.jsx`

## Next Steps

Phase 4 complete! Ready to:
1. Test end-to-end flow
2. Deploy backend (Railway/Render)
3. Deploy frontend (Vercel/Netlify)
