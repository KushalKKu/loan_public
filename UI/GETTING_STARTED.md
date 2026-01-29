# 🚀 Getting Started - Visual Guide

## Step-by-Step Setup

### Step 1: Read Documentation (2 minutes)
```
Start here:
├── [INDEX.md] ← Master index of all docs
└── [QUICK_START.md] ← 5-minute setup
```

### Step 2: Install Dependencies (1 minute)
```bash
cd UI
npm install
```

### Step 3: Start Backend (Terminal 1)
```bash
cd Backend
python -m uvicorn app.main:app --reload
```

Backend running at: `http://localhost:8000`

### Step 4: Start UI (Terminal 2)
```bash
cd UI
npm run dev
```

UI running at: `http://localhost:5173`

### Step 5: Open Browser
```
Visit: http://localhost:5173
```

### Step 6: Create Account
```
SignupPage:
  - Enter email (e.g., test@example.com)
  - Enter username (e.g., testuser)
  - Enter password (6+ chars)
  - Click "Create Account"
  ↓
  Auto-login → ChatPage
```

### Step 7: Start Chatting
```
ChatPage:
  - Type message in input
  - Press Enter or click Send
  - View response from bot
```

---

## Project Structure Overview

```
UI/
├── src/
│   ├── services/        ← API calls
│   │   ├── authApi.js   (login, register, logout)
│   │   └── chatApi.js   (send message)
│   │
│   ├── pages/           ← Full page components
│   │   ├── LoginPage.jsx
│   │   ├── SignupPage.jsx
│   │   └── ChatPage.jsx
│   │
│   ├── components/      ← Reusable components
│   │   ├── Chat/
│   │   │   ├── ChatWindow.jsx
│   │   │   ├── MessageBubble.jsx
│   │   │   └── ChatInput.jsx
│   │   ├── Layout/
│   │   │   └── Header.jsx
│   │   └── ProtectedRoute.jsx
│   │
│   ├── App.jsx          ← Main app with routes
│   └── main.jsx         ← Entry point
│
└── Documentation (8 files)
    ├── INDEX.md         ← Master index ⭐ START HERE
    ├── QUICK_START.md   ← Quick setup
    ├── SETUP_GUIDE.md   ← Detailed setup
    ├── IMPLEMENTATION_GUIDE.md
    ├── ARCHITECTURE.md
    ├── PROJECT_STRUCTURE.md
    ├── VERIFICATION_CHECKLIST.md
    └── RESTRUCTURE_SUMMARY.md
```

---

## Authentication Flow

```
┌─────────────────────────────────────────────┐
│ Visit http://localhost:5173                 │
└──────────────────┬──────────────────────────┘
                   │
         ┌─────────▼─────────┐
         │ Check localStorage│
         └────────┬────────┬─┘
                  │        │
         ┌────────▼──┐  ┌──▼──────────┐
         │ No token  │  │ Has token   │
         └─────┬─────┘  └──┬──────────┘
               │           │
         ┌─────▼─────┐     │
         │ LoginPage │     │
         └─────┬─────┘     │
               │           │
         ┌─────▼──────────┐│
         │ "Sign up here" ││
         │ Link to Signup ││
         └─────┬──────────┘│
               │           │
         ┌─────▼──────────┐│
         │ SignupPage     ││
         │ - Email        ││
         │ - Username     ││
         │ - Password     ││
         │ - Confirm Pwd  ││
         └─────┬──────────┘│
               │           │
         POST /auth/register
         or                │
         POST /auth/login  │
               │           │
         ┌─────▼───────────▼─┐
         │ Store Token       │
         │ Store User Data   │
         └──────────┬────────┘
                    │
             ┌──────▼──────┐
             │  ChatPage   │
             │  (Protected)│
             └──────┬──────┘
                    │
              ┌─────▼──────┐
              │ Send Chat  │
              │ Messages   │
              └────────────┘
```

---

## Component Hierarchy

```
App
├── LoginPage
│   ├── Form (email, password)
│   └── Submit → authService.login()
│
├── SignupPage
│   ├── Form (email, username, password)
│   └── Submit → authService.register()
│
└── ProtectedRoute → ChatPage
    ├── Header
    │   ├── User info
    │   └── Logout button
    │
    ├── ChatWindow
    │   └── MessageBubble[] (list of messages)
    │
    └── ChatInput
        ├── Text input
        └── Send button → chatService.sendMessage()
```

---

## File-by-File Guide

### Services (API Integration)

**authApi.js**
```javascript
authService.register(userData)     // Create account
authService.login(email, password) // Login
authService.logout()               // Logout
authService.getCurrentUser()       // Get user data
authService.isAuthenticated()      // Check if logged in
```

**chatApi.js**
```javascript
chatService.sendMessage(userId, text)  // Send message
chatService.getAccountInfo()           // Get account
chatService.getLoanInfo()              // Get loans
```

### Pages (Routes)

**LoginPage.jsx**
- Email input
- Password input
- Show/hide password toggle
- Login button
- Link to signup

**SignupPage.jsx**
- Full name input (optional)
- Email input
- Username input
- Password input
- Confirm password
- Real-time validation
- Signup button
- Link to login

**ChatPage.jsx**
- Header with user info
- Chat window with messages
- Chat input form
- Auto-scroll

### Components

**Header.jsx**
- Logo
- User name
- User email
- Logout button
- Mobile menu

**ChatWindow.jsx**
- Message list container
- Auto-scroll to bottom
- Empty state message

**MessageBubble.jsx**
- Avatar (user/bot)
- Message content
- Timestamp
- Markdown rendering

**ChatInput.jsx**
- Text input field
- Send button
- Loading state

**ProtectedRoute.jsx**
- Check authentication
- Redirect to login if not authenticated
- Render protected component

---

## Common Commands

### Installation
```bash
cd UI
npm install
```

### Development
```bash
npm run dev              # Start dev server
npm run lint            # Check code
npm run preview         # Preview build
```

### Production
```bash
npm run build           # Create production build
# Deploy the dist/ folder
```

---

## Testing the UI

### 1. Register Account
```
URL: http://localhost:5173/signup

Fill in:
- Email: test@example.com
- Username: testuser
- Password: password123
- Confirm: password123

Click: Create Account

Expected: Logged in → ChatPage
```

### 2. Send Message
```
Type: "Hello bot"
Press: Enter or click Send

Expected: Message appears → Bot responds
```

### 3. Logout
```
Click: Logout (in header)

Expected: Redirected to /login
```

### 4. Login Again
```
URL: http://localhost:5173/login

Fill in:
- Email: test@example.com
- Password: password123

Click: Sign In

Expected: Logged in → ChatPage
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "Cannot connect to server" | Ensure backend is running on port 8000 |
| "Port 5173 already in use" | `npm run dev -- --port 3000` |
| "Module not found" | `rm -rf node_modules && npm install` |
| "Login fails" | Check email/password are correct |
| "Page won't load" | Check browser console (F12) |

---

## Theme Colors

```
Primary Blue:     #0066B2  ← Main buttons, text
Dark Blue:        #003D82  ← Hover states
Light Blue:       #E8F1F8  ← Backgrounds
Accent Red:       #DA1710  ← Emphasis, errors
Gray:             #F3F4F6  ← Page background
```

---

## Browser DevTools Tips

### Check Authentication
```javascript
// In Console (F12):
localStorage.getItem('access_token')
localStorage.getItem('user')
```

### Check API Calls
```
Network Tab:
- POST /auth/register
- POST /auth/login
- POST /chat
```

### Debug State
```
React DevTools:
- Check component props
- Track state changes
```

---

## Documentation Navigation

```
START HERE:
│
├── [INDEX.md]               ← Master index
│
├── Quick Start (5 min)
│   └── [QUICK_START.md]
│
├── Setup (15 min)
│   └── [SETUP_GUIDE.md]
│
├── Development (20 min)
│   ├── [IMPLEMENTATION_GUIDE.md]
│   ├── [ARCHITECTURE.md]
│   └── [PROJECT_STRUCTURE.md]
│
└── Reference (5 min)
    ├── [VERIFICATION_CHECKLIST.md]
    ├── [RESTRUCTURE_SUMMARY.md]
    └── [COMPLETE.md]
```

---

## Key Features Overview

### ✅ Authentication
- Email & password login
- User registration
- Session management
- Protected routes

### ✅ Chat
- Real-time messaging
- Message history
- Auto-scroll
- Markdown support

### ✅ Design
- Westpac banking theme
- Professional styling
- Responsive layout
- Mobile-friendly

### ✅ Code Quality
- Modular structure
- Reusable components
- Clean architecture
- Well documented

---

## Next Steps After Setup

1. ✅ Create a test account
2. ✅ Send test messages
3. ✅ Test logout/login
4. ✅ Test on mobile (DevTools)
5. ✅ Customize colors if needed
6. ✅ Add more features
7. ✅ Deploy to production

---

## Resources

- Frontend: React, React Router, Tailwind CSS
- Backend: FastAPI (already set up)
- HTTP: Axios
- Icons: Lucide React

---

## Summary

```
┌─────────────────────────────────────────┐
│  UI IS READY TO USE!                    │
├─────────────────────────────────────────┤
│  ✅ Authentication system               │
│  ✅ Chat interface                      │
│  ✅ Westpac theme                       │
│  ✅ Responsive design                   │
│  ✅ Full documentation                  │
│  ✅ Production ready                    │
├─────────────────────────────────────────┤
│  1. npm install                         │
│  2. npm run dev                         │
│  3. Visit http://localhost:5173         │
│  4. Sign up & start chatting            │
└─────────────────────────────────────────┘
```

---

**You're all set! Happy coding!** 🚀
