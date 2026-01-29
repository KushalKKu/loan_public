# Quick Start Guide\n\n## Prerequisites\n- Node.js v16+\n- npm or yarn\n- Backend running on http://localhost:8000\n\n## Setup\n\n1. **Install Dependencies**\n```bash\ncd UI\nnpm install\n```\n\n2. **Start Development Server**\n```bash\nnpm run dev\n```\n\nApp runs on http://localhost:5173\n\n## Login Flow\n\n1. Navigate to http://localhost:5173/login\n2. Enter email and password\n3. Click \"Sign In\"\n4. Token stored in localStorage\n5. Redirected to /chat\n\n## Register Flow\n\n1. Navigate to http://localhost:5173/signup\n2. Fill in registration form\n3. Click \"Create Account\"\n4. Auto-logged in and redirected to /chat\n\n## Using Chat\n\n1. Type message in input field\n2. Click \"Send\" or press Enter\n3. Message sent to backend via POST /chat\n4. Bot response displayed in chat\n\n## Key Points\n\n- Token stored as \"token\" in localStorage\n- User data stored in component state\n- JWT token sent in Authorization header\n- Auto-logout on 401 responses\n- ChatPage protected - requires valid token\n\n## Troubleshooting\n\n**Can't login?**\n- Ensure backend is running on localhost:8000\n- Check credentials are correct\n- Check browser console for errors\n\n**Chat not working?**\n- Verify token in localStorage\n- Check Authorization header is being sent\n- Ensure user_id is included in message\n\n**CORS errors?**\n- Backend must enable CORS for localhost:5173\n- Check backend configuration Guide - Loan Assistant UI

Get the UI up and running in minutes!

## 🚀 Quick Start (5 minutes)

### 1. Install Dependencies
```bash
cd UI
npm install
```

### 2. Ensure Backend is Running
```bash
# In another terminal, from Backend folder
cd Backend
python -m uvicorn app.main:app --reload
```

### 3. Start Development Server
```bash
npm run dev
```

### 4. Open in Browser
Visit: `http://localhost:5173`

### 5. Create an Account
- Click "Sign up here"
- Fill in the form
- Click "Create Account"
- You're logged in! ✅

## 📁 New Folder Structure

```
src/
├── services/          # API calls (authApi.js, chatApi.js)
├── pages/             # Full pages (LoginPage, SignupPage, ChatPage)
├── components/        # Reusable components
│   ├── Chat/         # Chat window, messages, input
│   ├── Layout/       # Header with logout
│   └── ProtectedRoute.jsx
├── App.jsx            # Routes definition
└── main.jsx           # Entry point
```

## 🔐 Authentication Flow

### Registration
```
SignupPage → Create Account → Stored Token → Auto Login → Chat
```

### Login
```
LoginPage → Enter Credentials → Stored Token → Chat
```

### Logout
```
Click Logout → Clear Token → Back to Login
```

## 💬 Chat Features

- **Send Messages**: Type and press Enter or click Send
- **Auto-scroll**: Always see latest messages
- **Markdown Support**: Bot responses support formatting
- **Loading States**: Visual feedback while waiting
- **Responsive**: Works on mobile and desktop

## 🎨 Westpac Theme

- **Primary Blue**: `#0066B2`
- **Accent Red**: `#DA1710`
- **Professional Look**: Banking-style UI
- **Responsive Design**: Mobile-friendly

## 📋 What You Can Do

### Login Page (`/login`)
- ✅ Enter email and password
- ✅ "Remember me" checkbox
- ✅ Link to signup
- ✅ "Forgot password?" link (UI only)

### Signup Page (`/signup`)
- ✅ Full name (optional)
- ✅ Email validation
- ✅ Username (3+ chars, alphanumeric)
- ✅ Password validation (6+ chars)
- ✅ Confirm password with matching indicator
- ✅ Terms & conditions

### Chat Page (`/chat`)
- ✅ View user profile in header
- ✅ Send/receive messages
- ✅ View message history
- ✅ Logout button

## 🔧 Configuration

### Change API URL
Edit in service files:
```javascript
// src/services/authApi.js
const API_BASE_URL = 'http://localhost:8000';

// src/services/chatApi.js
const API_BASE_URL = 'http://localhost:8000';
```

### Change Theme Colors
Edit `tailwind.config.js`:
```javascript
colors: {
  westpac: {
    red: '#DA1710',
    blue: '#0066B2',
    // ... more colors
  }
}
```

## 📚 File Locations

### Services (API Integration)
- `src/services/authApi.js` - Authentication
- `src/services/chatApi.js` - Chat messages

### Pages (Routes)
- `src/pages/LoginPage.jsx` - Login form
- `src/pages/SignupPage.jsx` - Registration form
- `src/pages/ChatPage.jsx` - Chat interface

### Components (UI)
- `src/components/Chat/ChatWindow.jsx` - Message display
- `src/components/Chat/MessageBubble.jsx` - Single message
- `src/components/Chat/ChatInput.jsx` - Message input
- `src/components/Layout/Header.jsx` - Navigation header
- `src/components/ProtectedRoute.jsx` - Route protection

### Main Files
- `src/App.jsx` - Routes and main app
- `src/main.jsx` - Entry point
- `src/App.css` - Styles
- `src/index.css` - Global styles

## 🐛 Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Port already in use | `npm run dev -- --port 3000` |
| Backend not connecting | Start backend on port 8000 |
| Can't register | Check email format and password length |
| Messages not sending | Clear localStorage and re-login |
| Page won't load | Check browser console for errors |

## 📱 Test Credentials

After creating an account during signup, use those credentials to login:
```
Email: your@email.com
Password: your_password_123
```

## 🎯 Next Steps

1. **Customize Colors**: Update theme in `tailwind.config.js`
2. **Add Features**: Create new pages in `src/pages/`
3. **Improve UX**: Add animations and transitions
4. **Deploy**: Build with `npm run build`

## 📖 Learn More

- [Implementation Guide](./IMPLEMENTATION_GUIDE.md) - Detailed architecture
- [Setup Guide](./SETUP_GUIDE.md) - Complete setup instructions
- [README](./README_NEW.md) - Full documentation

## 🚢 Production Build

```bash
# Create optimized build
npm run build

# Preview production build locally
npm run preview

# Deploy 'dist' folder to web server
```

## 💡 Tips

- **DevTools**: Use React DevTools browser extension
- **LocalStorage**: Your session is saved in browser storage
- **Logs**: Check browser console (F12) for debugging
- **Network**: Check Network tab to see API calls

## ✨ Features Checklist

- [x] User registration with validation
- [x] User login with JWT authentication
- [x] Protected chat page (requires login)
- [x] Chat interface with message history
- [x] Auto-scroll to latest messages
- [x] Logout functionality
- [x] Responsive mobile design
- [x] Westpac banking theme
- [x] Error handling
- [x] Loading states

## 🎉 Ready to Go!

Your Loan Assistant UI is now set up with:
- ✅ Full authentication system
- ✅ Protected routes
- ✅ Chat interface
- ✅ Westpac theme
- ✅ Responsive design

Start chatting! 💬

---

**Need help?** Check the documentation files or ensure your backend is running.
