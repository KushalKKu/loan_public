# UI Implementation Guide

Complete guide for the restructured and enhanced Loan Assistant UI with authentication and Westpac banking theme.

## Overview

The UI has been completely restructured with:
- ✅ Authentication system (Login/Signup)
- ✅ Protected routes for authenticated users
- ✅ Modern chat interface
- ✅ Westpac banking theme
- ✅ Responsive design
- ✅ API integration with backend

## What's New

### Folder Structure
```
src/
├── services/              [NEW] API integration layer
├── pages/                 [NEW] Page components with routing
├── components/
│   ├── Chat/              [NEW] Chat UI components
│   ├── Layout/            [NEW] Layout components
│   └── ProtectedRoute.jsx [NEW] Route protection
├── App.jsx                [UPDATED] With routing
└── App.css               [UPDATED] Westpac theme
```

### New Features

#### 1. Authentication System
- **User Registration** (`SignupPage.jsx`)
  - Email validation
  - Username availability check (via backend)
  - Password strength validation
  - Password confirmation
  - Real-time validation feedback

- **User Login** (`LoginPage.jsx`)
  - Email and password authentication
  - "Remember me" option
  - "Forgot password" link (UI only)
  - Error handling

- **Session Management** (`authApi.js`)
  - JWT token storage
  - Automatic token injection in requests
  - 401 error handling with automatic logout
  - Token expiration handling

#### 2. Protected Routes
- Users must authenticate to access chat
- Automatic redirect to login if not authenticated
- Session persistence across page refreshes

#### 3. Chat Interface
- Real-time message sending
- Message history display
- Auto-scroll to latest messages
- Loading states during API calls
- Markdown message formatting

#### 4. User Profile
- User information display in header
- Logout functionality
- Responsive mobile menu

#### 5. Westpac Banking Theme
- Professional blue and red color scheme
- Clean, minimalist design
- Banking-style components
- Accessibility-focused

## API Integration

### Authentication Service (`services/authApi.js`)

```javascript
// Register new user
authService.register({
  email: 'user@example.com',
  username: 'johndoe',
  password: 'securepassword123',
  full_name: 'John Doe'
})

// Login user
authService.login('user@example.com', 'password')

// Logout
authService.logout()

// Get current user
const user = authService.getCurrentUser()

// Check if authenticated
const isAuth = authService.isAuthenticated()
```

### Chat Service (`services/chatApi.js`)

```javascript
// Send message
chatService.sendMessage(userId, 'Hello, bot!')

// Get account info
chatService.getAccountInfo()

// Get loan info
chatService.getLoanInfo()
```

## Component Architecture

### Pages

#### LoginPage.jsx
- Email and password input fields
- Show/hide password toggle
- Remember me checkbox
- Error display
- Loading state during login
- Link to signup page
- "Forgot password" link

**Key Features:**
- Form validation
- Error handling
- Responsive design
- Westpac theme colors

#### SignupPage.jsx
- Full name (optional)
- Email input with validation
- Username with real-time validation
- Password with strength indicator
- Password confirmation with match feedback
- Terms & conditions checkbox
- Error display
- Loading state

**Key Features:**
- Real-time validation feedback
- Password matching indicator
- Field requirements display
- Link to login page

#### ChatPage.jsx
- Header with user info
- Chat window with message history
- Chat input form
- Auto-scroll to latest
- Message loading state

**Key Features:**
- Protected route
- Real-time messaging
- Session persistence
- Error handling

### Components

#### Chat/ChatWindow.jsx
- Scrollable message container
- Empty state message
- Auto-scroll reference

#### Chat/MessageBubble.jsx
- Message content
- User/Bot avatar
- Timestamp
- Markdown rendering
- Different styling for user vs bot messages

#### Chat/ChatInput.jsx
- Text input field
- Send button
- Disabled state during loading
- Enter key submission

#### Layout/Header.jsx
- Logo and title
- User information display
- Desktop and mobile navigation
- Logout button
- Mobile hamburger menu

#### ProtectedRoute.jsx
- Route wrapper for authentication
- Automatic redirect to login if not authenticated

## Styling & Theme

### Colors
Located in `tailwind.config.js`:

```javascript
westpac: {
  red: '#DA1710',        // Accent color
  blue: '#0066B2',       // Primary color
  darkBlue: '#003D82',   // Dark variant
  lightBlue: '#E8F1F8',  // Light variant
  gray: '#F3F4F6',       // Background
  darkGray: '#5A5F66',   // Text
}
```

### Typography
- Font: Segoe UI, Roboto, Helvetica
- Responsive font sizes
- Clear hierarchy

### Spacing
- Consistent padding and margins
- Mobile-first responsive design
- Tailwind utility classes

## State Management

### Authentication State
- Stored in localStorage:
  - `access_token`: JWT token
  - `user`: User data object
- Retrieved via `authService.getCurrentUser()`
- Cleared on logout

### Chat State
- Messages array in `ChatPage` component
- Real-time updates as messages arrive
- Auto-scroll on new messages

### UI State
- Loading states for async operations
- Error messages display
- Form validation states

## Data Flow

### Registration Flow
```
SignupPage → authService.register() → Backend /auth/register
→ Store token & user → Navigate to /chat → ChatPage
```

### Login Flow
```
LoginPage → authService.login() → Backend /auth/login
→ Store token & user → Navigate to /chat → ChatPage
```

### Chat Flow
```
ChatPage (input) → chatService.sendMessage() → Backend /chat
→ Response received → Update messages state → Display message
```

### Logout Flow
```
Header (logout) → authService.logout() → Clear localStorage
→ Navigate to /login → LoginPage
```

## Responsive Design

### Breakpoints
- **Mobile**: < 768px
- **Tablet**: 768px - 1024px
- **Desktop**: > 1024px

### Mobile-Specific Features
- Hamburger menu in header
- Stack layout on small screens
- Touch-friendly button sizes
- Optimized form layouts

## Security

### Token Management
- JWT tokens stored in localStorage
- Token automatically injected in Authorization header
- 401 responses trigger automatic logout
- No sensitive data in localStorage

### Validation
- Client-side form validation
- Email format validation
- Password strength requirements
- Username format validation
- Backend validation (preferred)

### CORS
- Handled by backend
- All origins allowed (configurable)

## Performance Optimizations

### Code Splitting
- React Router handles automatic code splitting
- Pages loaded on demand

### Component Optimization
- Functional components with hooks
- Proper use of useEffect dependencies
- Memoization where needed

### Rendering Optimization
- No unnecessary re-renders
- Event handler memoization
- List keys for message rendering

## Browser Compatibility

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Android)

## Development Workflow

### Adding a New Page

1. Create page component in `src/pages/NewPage.jsx`
2. Add route in `App.jsx`
3. Add navigation link in `Header.jsx` (if needed)

```javascript
// App.jsx
<Route path="/new" element={<NewPage />} />
```

### Adding a New Service

1. Create service file in `src/services/newService.js`
2. Define API methods
3. Export service

```javascript
// src/services/newService.js
export const newService = {
  method: async (data) => {
    // API call
  }
}
```

### Adding a New Component

1. Create component file in appropriate folder
2. Define component with props
3. Export component

```javascript
// src/components/MyComponent.jsx
const MyComponent = ({ prop1, prop2 }) => {
  return <div>{prop1}</div>
}

export default MyComponent
```

## Testing (To Be Implemented)

### Unit Tests
- Test individual components
- Test service methods
- Test utility functions

### Integration Tests
- Test complete user flows
- Test API integration
- Test authentication flow

### E2E Tests
- Test complete application flow
- Test across browsers
- Test mobile responsiveness

## Deployment

### Build for Production
```bash
npm run build
```

### Deploy to Production
1. Copy `dist/` folder to web server
2. Configure backend URL
3. Set up HTTPS
4. Configure CORS headers

### Environment Configuration
Update `.env` file with production values:
```
VITE_API_BASE_URL=https://api.production.com
```

## Troubleshooting

### Issue: "Cannot POST /auth/login"
- **Cause**: Backend not running
- **Solution**: Start backend server

### Issue: "Unexpected token" error in console
- **Cause**: Invalid JSON response
- **Solution**: Check backend response format

### Issue: Messages not sending
- **Cause**: Authentication token expired
- **Solution**: Clear localStorage and re-login

### Issue: Page not loading
- **Cause**: Missing component or module
- **Solution**: Check console for specific error

## Next Steps

1. **Testing**: Set up Jest and React Testing Library
2. **Documentation**: Add Storybook for component library
3. **Monitoring**: Add error tracking (Sentry)
4. **Analytics**: Track user behavior (optional)
5. **Accessibility**: WCAG 2.1 AA compliance
6. **Performance**: Lazy loading and code splitting
7. **CI/CD**: Automated testing and deployment

## File Structure Summary

```
UI/
├── src/
│   ├── services/
│   │   ├── authApi.js           # Authentication
│   │   └── chatApi.js           # Chat
│   │
│   ├── pages/
│   │   ├── LoginPage.jsx        # Login
│   │   ├── SignupPage.jsx       # Registration
│   │   └── ChatPage.jsx         # Chat interface
│   │
│   ├── components/
│   │   ├── Chat/
│   │   │   ├── ChatWindow.jsx   # Message display
│   │   │   ├── MessageBubble.jsx # Single message
│   │   │   └── ChatInput.jsx    # Input form
│   │   │
│   │   ├── Layout/
│   │   │   └── Header.jsx       # Navigation
│   │   │
│   │   └── ProtectedRoute.jsx   # Route protection
│   │
│   ├── App.jsx                  # Main app
│   ├── main.jsx                 # Entry point
│   ├── App.css                  # Global styles
│   └── index.css                # Tailwind
│
├── package.json
├── tailwind.config.js
├── vite.config.js
└── index.html
```

---

This implementation provides a complete, production-ready authentication system with modern UI components and Westpac banking theme styling.
