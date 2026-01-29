# Loan Assistant UI - Architecture

## Overview

The UI is built with React 19.2.0 and uses a component-based architecture with clear separation of concerns. The application implements JWT-based authentication with protected routes and real-time chat functionality.

## Technology Stack

- **Frontend Framework**: React 19.2.0
- **Build Tool**: Vite
- **Routing**: React Router DOM 6.28.0
- **Styling**: Tailwind CSS 4.1.18
- **HTTP Client**: Fetch API
- **State Management**: React Hooks
- **Backend API**: HTTP REST at localhost:8000

## Key Features

1. **Authentication**: JWT token-based login and registration
2. **Protected Routes**: Chat page requires valid token
3. **Real-time Chat**: Fetch-based API calls to backend
4. **Responsive Design**: Mobile-friendly Westpac theme
5. **Token Management**: localStorage persistence

## Data Flow

User Input -> Component Handler -> Service Layer -> API Call -> Backend Response -> State Update -> Re-render

## Authentication Architecture

```
LoginPage/SignupPage
    ↓
authApi.js (login/register functions)
    ↓
Backend (/auth/login or /auth/register)
    ↓
JWT Token + User Data returned
    ↓
localStorage.setItem("token", data.access_token)
    ↓
App.js sets user state
    ↓
Protected routes check authentication
    ↓
ChatPage accessible
```

## Component Architecture

All components use React Hooks:
- useState for local state management
- useEffect for side effects and API calls
- useRef for DOM references (e.g., auto-scroll)
- useNavigate for client-side routing
- useCallback for optimized handlers & Data Flow Diagram

## Project Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    LOAN ASSISTANT UI                         │
│                   (React + Vite)                             │
└─────────────────────────────────────────────────────────────┘
                              │
                ┌─────────────┼─────────────┐
                │             │             │
        ┌──────────────┐ ┌────────────┐ ┌──────────────┐
        │   Pages      │ │ Components │ │   Services   │
        ├──────────────┤ ├────────────┤ ├──────────────┤
        │ LoginPage    │ │ Header     │ │ authApi.js   │
        │ SignupPage   │ │ ChatWindow │ │ chatApi.js   │
        │ ChatPage     │ │ MessageUI  │ │              │
        │              │ │ ChatInput  │ │              │
        └──────────────┘ └────────────┘ └──────────────┘
                │             │             │
                └─────────────┼─────────────┘
                              │
                    ┌─────────────────────┐
                    │  App.jsx (Router)   │
                    │                     │
                    │ Routes:             │
                    │ /login              │
                    │ /signup             │
                    │ /chat (protected)   │
                    └─────────────────────┘
                              │
                    ┌─────────┴─────────┐
                    │                   │
            ┌───────────────────┐  ┌──────────────────────┐
            │  localStorage     │  │  Backend API         │
            ├───────────────────┤  ├──────────────────────┤
            │ access_token      │  │ http://localhost:8000│
            │ user (JSON)       │  │                      │
            └───────────────────┘  │ POST /auth/register  │
                    │              │ POST /auth/login     │
                    │              │ POST /chat           │
                    │              │ GET  /account        │
                    │              │ GET  /loans          │
                    └──────────────────────────────────────┘
```

## Component Hierarchy

```
App (Router)
├── LoginPage
│   ├── Header (Auth)
│   ├── Form
│   │   ├── Email Input
│   │   ├── Password Input
│   │   └── Submit Button
│   └── Signup Link
│
├── SignupPage
│   ├── Header (Auth)
│   ├── Form
│   │   ├── Full Name Input
│   │   ├── Email Input
│   │   ├── Username Input
│   │   ├── Password Input
│   │   ├── Confirm Password
│   │   └── Submit Button
│   └── Login Link
│
└── ProtectedRoute
    └── ChatPage
        ├── Header
        │   ├── Logo
        │   ├── Title
        │   ├── User Info
        │   └── Logout Button
        ├── ChatWindow
        │   └── MessageBubble[]
        │       ├── Avatar
        │       ├── Message Content
        │       └── Timestamp
        └── ChatInput
            ├── Text Input
            └── Send Button
```

## Authentication Flow

```
┌──────────────┐
│   Start      │
└──────┬───────┘
       │
       ▼
┌─────────────────┐      ┌──────────────────┐
│   User Visits   │──yes─►│  Redirect to     │
│   /chat?        │      │  /login          │
└────────┬────────┘      └──────────────────┘
         │ no
         ▼
    (Authenticated)
         │
         ▼
   ┌──────────────┐
   │  Chat Page   │
   │  Active      │
   └──────────────┘


Registration Flow:
┌────────────────┐
│ SignupPage     │
└────────┬───────┘
         │
         ▼
┌────────────────────────┐
│ Validate Form          │
│ - Email valid          │
│ - Username 3+ chars    │
│ - Password 6+ chars    │
│ - Passwords match      │
└────────┬───────────────┘
         │ valid
         ▼
┌────────────────────────┐
│ POST /auth/register    │
│ (authApi.register)     │
└────────┬───────────────┘
         │
         ▼
┌────────────────────────┐
│ Backend Validation     │
│ - Email unique         │
│ - Username unique      │
│ - Hash password        │
└────────┬───────────────┘
         │ success
         ▼
┌────────────────────────┐
│ Return JWT Token       │
│ + User Data            │
└────────┬───────────────┘
         │
         ▼
┌────────────────────────┐
│ Store in localStorage  │
│ - access_token         │
│ - user                 │
└────────┬───────────────┘
         │
         ▼
┌────────────────────────┐
│ Redirect to /chat      │
│ Auto-logged in         │
└────────────────────────┘


Login Flow:
┌────────────────┐
│  LoginPage     │
└────────┬───────┘
         │
         ▼
┌────────────────────────┐
│ Validate Form          │
│ - Email valid          │
│ - Password not empty   │
└────────┬───────────────┘
         │ valid
         ▼
┌────────────────────────┐
│ POST /auth/login       │
│ (authApi.login)        │
└────────┬───────────────┘
         │
         ▼
┌────────────────────────┐
│ Backend Validation     │
│ - Email exists         │
│ - Password correct     │
│ - Account active       │
└────────┬───────────────┘
         │ success
         ▼
┌────────────────────────┐
│ Return JWT Token       │
│ + User Data            │
└────────┬───────────────┘
         │
         ▼
┌────────────────────────┐
│ Store in localStorage  │
│ - access_token         │
│ - user                 │
└────────┬───────────────┘
         │
         ▼
┌────────────────────────┐
│ Redirect to /chat      │
│ Auto-logged in         │
└────────────────────────┘


Logout Flow:
┌──────────────────┐
│ Click Logout     │
│ (Header button)  │
└────────┬─────────┘
         │
         ▼
┌──────────────────────────┐
│ authService.logout()     │
│ - Remove access_token    │
│ - Remove user from       │
│   localStorage           │
└────────┬─────────────────┘
         │
         ▼
┌──────────────────┐
│ Redirect to /login│
└──────────────────┘
```

## Chat Message Flow

```
┌──────────────────┐
│   User Types     │
│   Message        │
└────────┬─────────┘
         │
         ▼
┌──────────────────────────────┐
│  ChatInput Component          │
│  handleSubmit()              │
└────────┬─────────────────────┘
         │
         ▼
┌──────────────────────────────┐
│  Validate Message            │
│  - Not empty                 │
│  - Not just whitespace       │
└────────┬─────────────────────┘
         │ valid
         ▼
┌──────────────────────────────┐
│  Add User Message to UI      │
│  - Add to messages array     │
│  - Display in ChatWindow     │
│  - Clear input field         │
└────────┬─────────────────────┘
         │
         ▼
┌──────────────────────────────┐
│  chatService.sendMessage()   │
│  POST /chat                  │
│  - user_id                   │
│  - text                      │
│  - Authorization: Bearer {token}
└────────┬─────────────────────┘
         │
         ▼
┌──────────────────────────────┐
│  Backend Processing          │
│  - Agent processes message   │
│  - Generate response         │
│  - Return response text      │
└────────┬─────────────────────┘
         │ success
         ▼
┌──────────────────────────────┐
│  Receive Bot Response        │
│  - response.data.response    │
└────────┬─────────────────────┘
         │
         ▼
┌──────────────────────────────┐
│  Add Bot Message to UI       │
│  - Add to messages array     │
│  - Display in ChatWindow     │
│  - Auto-scroll to bottom     │
└────────┬─────────────────────┘
         │
         ▼
┌──────────────────────────────┐
│  Message Rendered            │
│  - MessageBubble component   │
│  - Markdown formatted        │
│  - Timestamp displayed       │
└──────────────────────────────┘
```

## State Management

```
Component State (React)
├── ChatPage
│   ├── messages: Array
│   │   └── { id, role, text, timestamp }
│   ├── loading: Boolean
│   ├── user: Object
│   └── messagesEndRef: Ref
│
├── LoginPage
│   ├── formData: Object
│   │   ├── email
│   │   └── password
│   ├── loading: Boolean
│   ├── error: String
│   └── showPassword: Boolean
│
├── SignupPage
│   ├── formData: Object
│   │   ├── email
│   │   ├── username
│   │   ├── password
│   │   ├── confirmPassword
│   │   └── full_name
│   ├── loading: Boolean
│   ├── error: String
│   ├── showPassword: Boolean
│   ├── validations: Object
│   │   ├── password
│   │   └── match
│   └── showConfirmPassword: Boolean
│
└── Header
    └── showMenu: Boolean


localStorage (Persistent)
├── access_token: String (JWT)
└── user: Object
    ├── user_id
    ├── email
    ├── username
    └── (any other user data)
```

## API Request/Response Flow

```
Request from UI:
┌─────────────────────────────┐
│ axios.post('/auth/register')│
├─────────────────────────────┤
│ Headers:                    │
│ - Content-Type: application/json
│ - Authorization: Bearer {token}
│                             │
│ Body:                       │
│ {                           │
│   "email": "...",          │
│   "username": "...",       │
│   "password": "...",       │
│   "full_name": "..."       │
│ }                           │
└────────────────────────────►│
                              │
                    Backend API
                              │
Response from Backend:        │
┌─────────────────────────────┐
│ 201 Created or 400 Error    │
├─────────────────────────────┤
│ Response (Success):         │
│ {                           │
│   "access_token": "...",   │
│   "token_type": "bearer",  │
│   "user_id": 1,            │
│   "email": "...",          │
│   "username": "..."        │
│ }                           │
│                             │
│ Response (Error):           │
│ {                           │
│   "detail": "Email already  │
│   registered"               │
│ }                           │
└─────────────────────────────┘


Interceptors:

Request Interceptor:
  1. Get token from localStorage
  2. Add to Authorization header
  3. Send request

Response Interceptor:
  1. Check status code
  2. If 401 (Unauthorized):
     - Remove token from localStorage
     - Remove user from localStorage
     - Redirect to /login
  3. Else:
     - Return response
```

## Authentication State Machine

```
                    ┌─────────────────┐
                    │  NOT_AUTHENTICATED
                    └────────┬─────────┘
                             │
                    ┌────────▼──────┐
                    │  LoginPage or │
                    │  SignupPage   │
                    └────────┬──────┘
                             │
                    ┌────────▼──────────────┐
                    │  Submit Credentials   │
                    └────────┬──────────────┘
                             │
                    ┌────────▼──────────────┐
                    │  API Call            │
                    │  (/auth/login or     │
                    │   /auth/register)    │
                    └────────┬──────────────┘
                             │
                    ┌────────▼──────────────┐
                    │  Validation Success? │
                    └─┬──────────────┬─────┘
                      │ No           │ Yes
                      ▼              ▼
              ┌──────────────┐  ┌──────────────────┐
              │ Show Error   │  │ Store Token &    │
              │ Stay on Page │  │ User Data        │
              └──────────────┘  │ (localStorage)   │
                                └────────┬─────────┘
                                         │
                                ┌────────▼──────┐
                            ┌───┤ AUTHENTICATED  │
                            │   └────────────────┘
                            │
                            │
                     ┌──────▼──────────┐
                     │  ChatPage       │
                     │  (Protected)    │
                     └──────┬──────────┘
                            │
                     ┌──────▼──────────┐
                     │  Click Logout   │
                     └──────┬──────────┘
                            │
                     ┌──────▼──────────────┐
                     │  Clear localStorage │
                     │  - Token           │
                     │  - User Data       │
                     └──────┬──────────────┘
                            │
                     ┌──────▼──────────┐
                     │  NOT_AUTHENTICATED
                     │  Redirect: /login
                     └──────────────────┘
```

## Component Data Flow

```
App
├── isAuthenticated?
├─ No → LoginPage/SignupPage
│   ├── Form Input
│   ├── Validation
│   ├── API Call (authApi)
│   ├── Store Token
│   └── Redirect to /chat
│
└─ Yes → ChatPage (Protected)
    ├── Header
    │   ├── User Info
    │   └── Logout Button
    │       └── authService.logout()
    │
    ├── ChatWindow
    │   ├── Messages Array
    │   └── MessageBubble[]
    │       ├── Avatar
    │       ├── Content
    │       └── Timestamp
    │
    └── ChatInput
        ├── Text Input
        └── Send Button
            └── chatService.sendMessage()
                ├── API Call
                └── Add to Messages
```

## Theme Color System

```
Westpac Banking Theme Colors

Primary: Blue
├── Light Blue (#E8F1F8)    ← Backgrounds, light states
├── Primary Blue (#0066B2)  ← Main elements, buttons
└── Dark Blue (#003D82)     ← Hover states, dark elements

Accent: Red
├── Accent Red (#DA1710)    ← Important elements, CTA

Neutral: Gray
├── Light Gray (#F3F4F6)    ← Page background
├── Medium Gray (#D1D5DB)   ← Borders, dividers
└── Dark Gray (#5A5F66)     ← Text, inputs

Usage:
- Buttons: Primary Blue
- Links: Primary Blue (with underline on hover)
- Forms: Gray backgrounds, Blue focus
- Messages: Blue for user, White with border for bot
- Header: Primary Blue gradient
- Alerts: Red for errors, Green for success
- Hover: Dark Blue background
```

## Deployment Architecture

```
Development:
┌──────────────────┐         ┌──────────────────┐
│  UI (Port 5173)  ├────────►│  Backend (Port   │
│  npm run dev     │         │  8000)           │
└──────────────────┘         └──────────────────┘


Production:
┌──────────────────────┐
│  Web Server          │
│  (Nginx/Apache)      │
├──────────────────────┤
│  Static Files        │
│  ├── index.html      │
│  ├── assets/         │
│  ├── js/             │
│  └── css/            │
└──────┬───────────────┘
       │
       ▼
    Browser
       │
       └─────► Production Backend API
```

---

This architecture provides a complete, scalable, and maintainable solution for the Loan Assistant UI with secure authentication and modern React patterns.
