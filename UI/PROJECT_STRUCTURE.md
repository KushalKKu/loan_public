# Project Structure

## Directory Layout

```
UI/
├── src/
│   ├── App.jsx                    # Main app with routing
│   ├── main.jsx                   # Vite entry point
│   ├── App.css                    # Global styles
│   ├── index.css                  # Base styles
│   │
│   ├── pages/                     # Page components
│   │   ├── LoginPage.jsx          # Login form page
│   │   ├── SignupPage.jsx         # Registration form page
│   │   └── ChatPage.jsx           # Chat interface (protected)
│   │
│   ├── components/                # Reusable components
│   │   ├── Chat/
│   │   │   ├── ChatWindow.jsx     # Message display & handling
│   │   │   ├── ChatInput.jsx      # Message input form
│   │   │   └── MessageBubble.jsx  # Individual message component
│   │   │
│   │   └── Layout/
│   │       └── Header.jsx         # Navigation header
│   │
│   ├── services/                  # API integration
│   │   ├── authApi.js             # Authentication functions
│   │   └── chatApi.js             # Chat API functions
│   │
│   └── assets/                    # Images, icons, etc.
│
├── public/                        # Static files
├── index.html                     # HTML entry point
├── vite.config.js                 # Vite configuration
├── tailwind.config.js             # Tailwind CSS config
├── postcss.config.js              # PostCSS config
├── eslint.config.js               # ESLint configuration
├── package.json                   # Dependencies
├── package-lock.json              # Lock file
└── .env.example                   # Environment variables template
```

## File Descriptions

### Pages
- **LoginPage.jsx**: Email/password login form with error handling
- **SignupPage.jsx**: User registration form with validation
- **ChatPage.jsx**: Protected page displaying chat interface

### Components
- **ChatWindow.jsx**: Manages messages state, sends messages, displays responses
- **ChatInput.jsx**: Text input field with send button
- **MessageBubble.jsx**: Renders individual messages with styling
- **Header.jsx**: Navigation bar with user info and logout

### Services
- **authApi.js**: login(), register(), getCurrentUser() functions
- **chatApi.js**: sendMessage() function with token authorization

### App.jsx
- Routes configuration
- Authentication state management
- Protected route logic Visualization

## Complete File Tree

```
loan-chatbot/
├── Backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── agents/
│   │   ├── api/
│   │   │   ├── auth.py
│   │   │   └── chat.py
│   │   ├── core/
│   │   │   ├── auth.py
│   │   │   ├── config.py
│   │   │   └── memory.py
│   │   ├── db/
│   │   ├── llms/
│   │   ├── mock/
│   │   ├── tools/
│   │   └── workflows/
│   ├── requirements.txt
│   ├── .env
│   ├── .env.example
│   └── [Documentation files]
│
└── UI/ ✨ [NEWLY RESTRUCTURED]
    ├── src/
    │   │
    │   ├── services/ ✨ NEW
    │   │   ├── authApi.js          ← Authentication service
    │   │   └── chatApi.js          ← Chat service
    │   │
    │   ├── pages/ ✨ NEW
    │   │   ├── LoginPage.jsx       ← Login form
    │   │   ├── SignupPage.jsx      ← Registration form
    │   │   └── ChatPage.jsx        ← Chat interface
    │   │
    │   ├── components/ ✨ REORGANIZED
    │   │   ├── Chat/ ✨ NEW
    │   │   │   ├── ChatWindow.jsx  ← Message display area
    │   │   │   ├── MessageBubble.jsx ← Single message
    │   │   │   └── ChatInput.jsx   ← Message input form
    │   │   │
    │   │   ├── Layout/ ✨ NEW
    │   │   │   └── Header.jsx      ← Navigation header
    │   │   │
    │   │   └── ProtectedRoute.jsx ✨ NEW ← Route protection
    │   │
    │   ├── App.jsx ✨ UPDATED       ← Main app with routing
    │   ├── main.jsx                ← Entry point
    │   ├── App.css ✨ UPDATED       ← Global Westpac theme styles
    │   └── index.css               ← Tailwind imports
    │
    ├── public/                     ← Static assets
    │
    ├── index.html                  ← HTML entry point
    ├── package.json ✨ UPDATED      ← Added react-router-dom
    ├── vite.config.js              ← Vite configuration
    ├── tailwind.config.js ✨ UPDATED ← Westpac theme colors
    ├── postcss.config.js           ← PostCSS configuration
    ├── eslint.config.js            ← ESLint rules
    ├── .env.example ✨ NEW         ← Environment template
    ├── .gitignore                  ← Git ignore rules
    │
    └── Documentation/ ✨ NEW
        ├── QUICK_START.md          ← 5-minute setup
        ├── SETUP_GUIDE.md          ← Complete setup
        ├── IMPLEMENTATION_GUIDE.md ← Architecture
        ├── ARCHITECTURE.md         ← Data flow diagrams
        ├── VERIFICATION_CHECKLIST.md ← Features list
        ├── RESTRUCTURE_SUMMARY.md  ← This restructuring
        └── README_NEW.md           ← Full documentation
```

## Component Dependency Tree

```
App.jsx (Root)
│
├── Router
│   ├── /login
│   │   └── LoginPage
│   │       ├── Header (auth)
│   │       ├── Form (email, password)
│   │       └── authService calls
│   │
│   ├── /signup
│   │   └── SignupPage
│   │       ├── Header (auth)
│   │       ├── Form (with validation)
│   │       └── authService calls
│   │
│   └── /chat (Protected)
│       └── ProtectedRoute
│           └── ChatPage
│               ├── Header
│               │   ├── Logo + Title
│               │   ├── User Info
│               │   └── Logout Button
│               │
│               ├── ChatWindow
│               │   └── MessageBubble[] (map)
│               │       ├── Avatar (bot/user)
│               │       ├── Message Content
│               │       │   └── ReactMarkdown
│               │       └── Timestamp
│               │
│               └── ChatInput
│                   ├── Text Input
│                   ├── Send Button
│                   └── chatService calls
```

## Module Dependency Tree

```
Services
├── authApi.js
│   ├── axios (axios instance)
│   ├── Request Interceptor
│   │   └── Token injection
│   ├── Response Interceptor
│   │   └── 401 error handling
│   └── Exported methods:
│       ├── register()
│       ├── login()
│       ├── logout()
│       ├── getCurrentUser()
│       ├── isAuthenticated()
│       └── getToken()
│
└── chatApi.js
    ├── axios (axios instance)
    ├── Request Interceptor
    │   └── Token injection
    ├── Response Interceptor
    │   └── 401 error handling
    └── Exported methods:
        ├── sendMessage()
        ├── getAccountInfo()
        └── getLoanInfo()


Pages
├── LoginPage.jsx
│   ├── useState (form, loading, error)
│   ├── useNavigate (react-router)
│   └── authService.login()
│
├── SignupPage.jsx
│   ├── useState (form, validations, loading, error)
│   ├── useNavigate (react-router)
│   └── authService.register()
│
└── ChatPage.jsx
    ├── useState (messages, loading, user)
    ├── useEffect (auth check, scroll)
    ├── useRef (message scroll)
    ├── useNavigate (react-router)
    ├── Header (component)
    ├── ChatWindow (component)
    ├── ChatInput (component)
    └── chatService.sendMessage()


Components
├── Chat/
│   ├── ChatWindow.jsx
│   │   ├── MessageBubble[] (mapped)
│   │   └── useRef (scroll end)
│   │
│   ├── MessageBubble.jsx
│   │   ├── User/Bot styling
│   │   ├── Lucide icons
│   │   └── ReactMarkdown
│   │
│   └── ChatInput.jsx
│       ├── useState (input)
│       ├── Lucide icons
│       └── onSendMessage (callback)
│
├── Layout/
│   └── Header.jsx
│       ├── useState (mobile menu)
│       ├── useNavigate (react-router)
│       ├── Lucide icons
│       └── authService.logout()
│
└── ProtectedRoute.jsx
    ├── Navigate (react-router)
    └── authService.isAuthenticated()
```

## Data Flow Diagram

```
Browser
│
├── localStorage
│   ├── access_token
│   └── user (JSON)
│
└── App.jsx
    │
    └── React Router
        │
        ├── LoginPage
        │   └── authService.login()
        │       └── axios POST /auth/login
        │           └── Backend
        │
        ├── SignupPage
        │   └── authService.register()
        │       └── axios POST /auth/register
        │           └── Backend
        │
        └── ChatPage (Protected)
            │
            ├── Header
            │   └── authService.logout()
            │
            ├── ChatWindow
            │   └── Display messages
            │
            └── ChatInput
                └── chatService.sendMessage()
                    └── axios POST /chat
                        └── Backend
```

## File Creation Timeline

```
Phase 1: Services (API Layer)
├── src/services/authApi.js ........... ✅
└── src/services/chatApi.js ........... ✅

Phase 2: Pages (Route Components)
├── src/pages/LoginPage.jsx ........... ✅
├── src/pages/SignupPage.jsx .......... ✅
└── src/pages/ChatPage.jsx ............ ✅

Phase 3: Components (UI)
├── src/components/Chat/ChatWindow.jsx ....... ✅
├── src/components/Chat/MessageBubble.jsx ... ✅
├── src/components/Chat/ChatInput.jsx ....... ✅
├── src/components/Layout/Header.jsx ........ ✅
└── src/components/ProtectedRoute.jsx ....... ✅

Phase 4: Configuration & Styling
├── package.json (updated) ............ ✅
├── tailwind.config.js (updated) ..... ✅
├── App.jsx (updated) ................. ✅
├── App.css (updated) ................. ✅
└── .env.example ...................... ✅

Phase 5: Documentation
├── QUICK_START.md .................... ✅
├── SETUP_GUIDE.md .................... ✅
├── IMPLEMENTATION_GUIDE.md ........... ✅
├── ARCHITECTURE.md ................... ✅
├── VERIFICATION_CHECKLIST.md ......... ✅
└── RESTRUCTURE_SUMMARY.md ............ ✅
```

## Size & Metrics

| Category | Count |
|----------|-------|
| Service Files | 2 |
| Page Components | 3 |
| Chat Components | 3 |
| Layout Components | 1 |
| Utility Components | 1 |
| **Total Components** | **8** |
| Configuration Files | 4 |
| Documentation Files | 6 |
| **Total New Files** | **22+** |
| Lines of Code | 1000+ |

## Import Graph

```
App.jsx
├── LoginPage
│   ├── authService (authApi.js)
│   ├── useNavigate
│   └── Lucide icons
│
├── SignupPage
│   ├── authService (authApi.js)
│   ├── useNavigate
│   └── Lucide icons
│
├── ChatPage
│   ├── Header
│   ├── ChatWindow
│   ├── ChatInput
│   ├── chatService (chatApi.js)
│   ├── authService (authApi.js)
│   └── useNavigate
│
├── ProtectedRoute
│   ├── authService (authApi.js)
│   └── Navigate
│
└── React Router
    ├── BrowserRouter
    ├── Routes
    └── Route


Header
├── useNavigate
├── authService (authApi.js)
└── Lucide icons


ChatWindow
├── MessageBubble
└── (props: messages, ref)


MessageBubble
├── Lucide icons
└── ReactMarkdown


ChatInput
├── Lucide icons
└── (props: onSendMessage, loading)


LoginPage
├── authService (authApi.js)
├── useNavigate
├── Lucide icons
└── (internal state)


SignupPage
├── authService (authApi.js)
├── useNavigate
├── Lucide icons
└── (internal state)


ChatPage
├── Header
├── ChatWindow
├── ChatInput
├── chatService (chatApi.js)
├── authService (authApi.js)
└── useNavigate
```

## Configuration Layers

```
Global Configuration
├── tailwind.config.js
│   ├── Colors (Westpac theme)
│   ├── Typography
│   └── Responsive breakpoints
│
├── vite.config.js
│   └── React plugin setup
│
├── postcss.config.js
│   ├── Tailwind
│   └── Autoprefixer
│
└── eslint.config.js
    └── Code quality rules


Environment Variables (.env.example)
├── VITE_API_BASE_URL
├── VITE_APP_NAME
├── VITE_APP_VERSION
├── VITE_SESSION_TIMEOUT
├── VITE_ENABLE_ANALYTICS
└── VITE_ENABLE_DARK_MODE


Component-level Configuration
├── src/services/authApi.js
│   └── API_BASE_URL = 'http://localhost:8000'
│
└── src/services/chatApi.js
    └── API_BASE_URL = 'http://localhost:8000'
```

## Styling Hierarchy

```
Global Styles
├── index.css
│   └── Tailwind imports
│
├── App.css
│   ├── CSS variables (Westpac colors)
│   ├── Global styles
│   ├── Scrollbar styling
│   ├── Input states
│   ├── Animations
│   └── Responsive rules
│
└── Component Styles (Inline with Tailwind)
    ├── LoginPage (Tailwind classes)
    ├── SignupPage (Tailwind classes)
    ├── ChatPage (Tailwind classes)
    ├── Header (Tailwind classes)
    ├── ChatWindow (Tailwind classes)
    ├── MessageBubble (Tailwind classes)
    └── ChatInput (Tailwind classes)


Tailwind Configuration (tailwind.config.js)
└── Westpac Theme
    ├── Colors
    ├── Typography
    ├── Spacing (inherited)
    └── Breakpoints (inherited)
```

## Runtime Execution Flow

```
Browser Start
│
├── Load index.html
│
├── Load main.jsx
│
├── Import React & ReactDOM
│
├── Import App.jsx
│   ├── Import React Router
│   ├── Import Pages (lazy loaded)
│   └── Import Components
│
├── Mount App in #root
│
├── Check localStorage
│   ├── If token exists
│   │   └── Load ChatPage
│   └── If no token
│       └── Load LoginPage
│
└── User Interaction
    ├── Form input → Validation → API Call → Store Token → Navigate
    └── Message input → API Call → Display Response
```

---

This visualization shows the complete structure of the refactored Loan Assistant UI with all new components, services, and documentation properly organized.
