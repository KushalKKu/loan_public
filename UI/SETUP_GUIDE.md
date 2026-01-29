# UI Setup Guide\n\n## Prerequisites\n- Node.js v16+\n- npm or yarn\n- Backend running on localhost:8000\n\n## Installation Steps\n\n### 1. Navigate to UI Directory\n```bash\ncd UI\n```\n\n### 2. Install Dependencies\n```bash\nnpm install\n```\n\nThis installs:\n- react (UI framework)\n- react-router-dom (routing)\n- vite (build tool)\n- tailwindcss (styling)\n- And other dependencies from package.json\n\n### 3. Start Development Server\n```bash\nnpm run dev\n```\n\nOutput:\n```\nVITE v5.x.x  ready in xxx ms\n\n➜  Local:   http://localhost:5173/\n➜  press h to show help\n```\n\n### 4. Open in Browser\nNavigate to http://localhost:5173\n\nYou should see the login page.\n\n## Backend Setup\n\nEnsure backend is running:\n```bash\ncd Backend\nuvicorn app.main:app --reload\n```\n\nBackend should be on http://localhost:8000\n\n## Environment Configuration\n\nCreate `.env` file if needed:\n```\nVITE_API_URL=http://localhost:8000\n```\n\nNote: Backend URL is hardcoded in authApi.js and chatApi.js\n\n## Build for Production\n\n```bash\nnpm run build\n```\n\nCreates optimized build in `dist/` directory.\n\n## Verify Setup\n\n1. ✅ Frontend running on localhost:5173\n2. ✅ Backend running on localhost:8000\n3. ✅ Can see login page\n4. ✅ Browser DevTools show no CORS errors\n5. ✅ localStorage available (check DevTools Application tab)\n\n## Troubleshooting\n\n**Port 5173 already in use**\n```bash\nnpm run dev -- --port 5174\n```\n\n**Module not found errors**\n```bash\nrm -rf node_modules\nnpm install\n```\n\n**CORS errors**\n- Check backend has CORS enabled\n- Verify backend URL in authApi.js and chatApi.js\n- Check backend is actually running\n\n**Blank page**\n- Check browser console (F12) for errors\n- Clear cache and refresh\n- Check DevTools Network tab for failed requests

This guide will help you get the Loan Assistant UI up and running.

## Prerequisites

- **Node.js**: Version 16.x or higher
- **npm**: Version 7.x or higher
- **Git**: For version control
- **Backend**: Loan Assistant backend running on `http://localhost:8000`

## Installation Steps

### 1. Navigate to UI Directory

```bash
cd UI
```

### 2. Install Dependencies

```bash
npm install
```

This will install all required packages from `package.json`:
- React 19.2.0
- React DOM 19.2.0
- React Router DOM 6.28.0
- Axios 1.13.2
- Tailwind CSS 4.1.18
- Lucide React Icons 0.562.0
- React Markdown 10.1.0

### 3. Verify Backend Connection

Before starting the UI, ensure your backend is running:

```bash
# In Backend directory
python -m uvicorn app.main:app --reload
```

Backend should be running on `http://localhost:8000`

### 4. Start Development Server

```bash
npm run dev
```

The UI will start on `http://localhost:5173` (or the next available port).

## Available Scripts

### Development
```bash
npm run dev
```
Starts the Vite development server with hot module replacement.

### Build
```bash
npm run build
```
Creates an optimized production build in the `dist/` folder.

### Preview
```bash
npm run preview
```
Locally preview the production build.

### Lint
```bash
npm run lint
```
Checks code quality with ESLint.

## Project Structure After Setup

```
UI/
├── node_modules/           # Dependencies
├── public/                 # Static assets
├── src/
│   ├── services/
│   │   ├── authApi.js
│   │   └── chatApi.js
│   ├── pages/
│   │   ├── LoginPage.jsx
│   │   ├── SignupPage.jsx
│   │   └── ChatPage.jsx
│   ├── components/
│   │   ├── Chat/
│   │   │   ├── ChatWindow.jsx
│   │   │   ├── MessageBubble.jsx
│   │   │   └── ChatInput.jsx
│   │   ├── Layout/
│   │   │   └── Header.jsx
│   │   └── ProtectedRoute.jsx
│   ├── App.jsx
│   ├── main.jsx
│   ├── App.css
│   └── index.css
├── index.html
├── package.json
├── vite.config.js
├── tailwind.config.js
├── postcss.config.js
└── eslint.config.js
```

## Folder Structure Explanation

### `/services`
API integration layer for backend communication.
- **authApi.js**: Handles authentication (login, register, logout)
- **chatApi.js**: Handles chat messages and data retrieval

### `/pages`
Full page components representing routes.
- **LoginPage.jsx**: User login interface
- **SignupPage.jsx**: User registration interface
- **ChatPage.jsx**: Main chat interface

### `/components`
Reusable UI components.
- **Chat/**: Chat-related components
- **Layout/**: Layout components like header
- **ProtectedRoute.jsx**: Route protection wrapper

## Configuration

### Backend Connection
Edit the API base URL in service files if needed:

```javascript
// src/services/authApi.js
// src/services/chatApi.js
const API_BASE_URL = 'http://localhost:8000';
```

### Theme Colors
Edit colors in `tailwind.config.js`:

```javascript
colors: {
  westpac: {
    red: '#DA1710',
    blue: '#0066B2',
    darkBlue: '#003D82',
    lightBlue: '#E8F1F8',
    gray: '#F3F4F6',
    darkGray: '#5A5F66',
  },
}
```

## First Time Usage

### 1. Start Backend
```bash
cd Backend
python -m uvicorn app.main:app --reload
```

### 2. Start UI in New Terminal
```bash
cd UI
npm run dev
```

### 3. Open Browser
Navigate to `http://localhost:5173`

### 4. Create Account
- Click "Sign up here" on login page
- Fill in registration form
- Click "Create Account"
- Automatically redirected to chat

### 5. Start Chatting
- Type a message
- Press Enter or click Send
- Receive response from bot

## Common Issues

### Port Already in Use
If port 5173 is already in use:
```bash
npm run dev -- --port 3000
```

### Module Not Found Error
```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

### Backend Connection Refused
- Ensure backend is running on port 8000
- Check firewall settings
- Verify API URL in service files

### CORS Error
Check backend CORS configuration in `app/main.py`:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Or specify your UI URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## Building for Production

### 1. Create Production Build
```bash
npm run build
```

### 2. Output Location
Built files are in `dist/` folder.

### 3. Deploy
Copy `dist/` contents to your web server.

### 4. Update API URL
For production, update `API_BASE_URL` in service files:
```javascript
const API_BASE_URL = 'https://your-production-api.com';
```

## Development Tips

### Hot Module Replacement
Changes to files automatically reload in browser without losing state.

### DevTools
- React DevTools browser extension
- Network tab to monitor API calls
- Console for debugging

### Local Storage
Authentication tokens are stored in browser localStorage:
- `access_token`: JWT token
- `user`: User data object

Clear with:
```javascript
localStorage.clear()
```

## Performance Optimization

### Code Splitting
React Router automatically code-splits pages.

### Image Optimization
Keep images optimized (JPG/PNG compression).

### Bundle Size
Monitor with:
```bash
npm run build -- --analyze
```

## Next Steps

1. **Customize Theme**: Update colors in `tailwind.config.js`
2. **Add Features**: Create new pages and components
3. **Improve UX**: Add animations and transitions
4. **Testing**: Set up Jest and React Testing Library
5. **Deployment**: Deploy to Vercel, Netlify, or your server

## Support

For issues or questions:
1. Check the README.md
2. Review error messages in console
3. Verify backend is running
4. Check network requests in DevTools

## Resources

- [React Documentation](https://react.dev)
- [React Router Documentation](https://reactrouter.com)
- [Tailwind CSS Documentation](https://tailwindcss.com)
- [Vite Documentation](https://vitejs.dev)

---

Happy coding! 🚀
