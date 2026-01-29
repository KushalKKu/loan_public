# Loan Assistant UI

A modern, responsive React-based authentication and chat interface with a Westpac banking theme.

## Project Structure

```
src/
├── services/
│   ├── authApi.js          # Authentication API integration
│   └── chatApi.js          # Chat API integration
│
├── pages/
│   ├── LoginPage.jsx       # User login page
│   ├── SignupPage.jsx      # User registration page
│   └── ChatPage.jsx        # Main chat interface
│
├── components/
│   ├── Chat/
│   │   ├── ChatWindow.jsx  # Message display container
│   │   ├── MessageBubble.jsx # Individual message component
│   │   └── ChatInput.jsx   # Message input form
│   │
│   ├── Layout/
│   │   └── Header.jsx      # Navigation header with logout
│   │
│   └── ProtectedRoute.jsx  # Route protection component
│
├── App.jsx                 # Main app with routing
├── main.jsx                # Entry point
├── App.css                 # Global styles
└── index.css               # Tailwind imports
```

## Features

### Authentication
- **User Registration**: Email, username, password validation
- **User Login**: Secure authentication with JWT tokens
- **Protected Routes**: Chat page only accessible when authenticated
- **Token Management**: Automatic token storage and refresh
- **Logout**: Clear session and redirect to login

### Chat Interface
- **Real-time Messaging**: Send and receive messages
- **Message Formatting**: Support for markdown formatting
- **Auto-scroll**: Messages automatically scroll to latest
- **Loading States**: Visual feedback during API calls
- **Responsive Design**: Works on desktop and mobile devices

### Design
- **Westpac Banking Theme**: Professional blue and red color scheme
- **Clean UI**: Modern, minimalist interface
- **Accessibility**: Semantic HTML and ARIA labels
- **Performance**: Optimized React components

## Installation

1. **Install dependencies**:
   ```bash
   npm install
   ```

2. **Install additional package** (if not already added):
   ```bash
   npm install react-router-dom
   ```

3. **Start development server**:
   ```bash
   npm run dev
   ```

4. **Build for production**:
   ```bash
   npm run build
   ```

## Configuration

### API Endpoints
The application expects a backend API running at `http://localhost:8000`.

**Authentication Endpoints**:
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user

**Chat Endpoints**:
- `POST /chat` - Send message to chatbot

### Environment Variables
No environment variables required for basic setup. The API base URL is hardcoded in the service files.

For production, consider using `.env` files:
```
VITE_API_BASE_URL=http://localhost:8000
```

## Theme Colors

### Westpac Banking Theme
- **Primary Blue**: `#0066B2`
- **Dark Blue**: `#003D82`
- **Accent Red**: `#DA1710`
- **Light Blue**: `#E8F1F8`
- **Gray**: `#F3F4F6`

These colors are configured in `tailwind.config.js` under the `westpac` namespace.

## Component Details

### Services
- **authApi.js**: Handles user registration, login, and authentication state
- **chatApi.js**: Manages chat message sending and account data retrieval

### Pages
- **LoginPage**: Email and password login form with validation
- **SignupPage**: User registration with password confirmation
- **ChatPage**: Main interface with header, chat window, and input field

### Components
- **Header**: Navigation with user info and logout button
- **ChatWindow**: Scrollable message display area
- **MessageBubble**: Individual message with timestamp and formatting
- **ChatInput**: Text input with send button
- **ProtectedRoute**: Route wrapper for authentication

## Usage

### Login
1. Navigate to `http://localhost:3000/login`
2. Enter email and password
3. Click "Sign In"
4. Redirected to chat page on success

### Register
1. Navigate to `http://localhost:3000/signup`
2. Fill in all required fields
3. Confirm password matches
4. Click "Create Account"
5. Automatically logged in and redirected to chat

### Chat
1. Type message in input field
2. Press Enter or click Send button
3. Message appears on screen
4. Wait for bot response
5. Continue conversation

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Dependencies

- **react**: UI library
- **react-dom**: React DOM rendering
- **react-router-dom**: Client-side routing
- **axios**: HTTP client
- **tailwindcss**: Utility-first CSS
- **lucide-react**: Icon library
- **react-markdown**: Markdown rendering

## Development

### Code Style
- Use functional components with hooks
- Use Tailwind CSS for styling
- Follow React naming conventions
- Keep components focused and reusable

### Testing
```bash
npm run lint
```

## Troubleshooting

### "Cannot connect to backend"
- Ensure backend is running on `http://localhost:8000`
- Check CORS settings in backend

### "Authentication failed"
- Clear browser localStorage: Open DevTools → Application → localStorage → Clear
- Ensure credentials are correct
- Check backend is running

### "Messages not sending"
- Verify authentication token is valid
- Check backend chat endpoint is working
- Ensure network connection is active

## License

© 2024 Loan Assistant. All rights reserved.
