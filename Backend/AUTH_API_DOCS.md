# Authentication API Documentation

## Overview
This document describes the authentication APIs for user registration and login with JWT token-based authentication.

## Base URL
```
http://localhost:8000/auth
```

## Endpoints

### 1. User Registration
**POST** `/auth/register`

Register a new user and receive a JWT token immediately.

#### Request Body
```json
{
  "email": "user@example.com",
  "username": "johndoe",
  "password": "securepassword123",
  "full_name": "John Doe"
}
```

#### Request Validation
- **email**: Must be a valid email address (unique)
- **username**: Alphanumeric, minimum 3 characters (must be unique)
- **password**: Minimum 6 characters
- **full_name**: Optional

#### Response (201 Created)
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user_id": 1,
  "email": "user@example.com",
  "username": "johndoe"
}
```

#### Error Responses
- **400 Bad Request**: Email already registered or username taken
- **422 Unprocessable Entity**: Validation error (invalid email, weak password, etc.)

#### Example cURL
```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "johndoe",
    "password": "securepassword123",
    "full_name": "John Doe"
  }'
```

---

### 2. User Login
**POST** `/auth/login`

Login with email and password to receive a JWT token.

#### Request Body
```json
{
  "email": "user@example.com",
  "password": "securepassword123"
}
```

#### Response (200 OK)
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user_id": 1,
  "email": "user@example.com",
  "username": "johndoe"
}
```

#### Error Responses
- **401 Unauthorized**: Invalid email or password
- **403 Forbidden**: User account is inactive
- **422 Unprocessable Entity**: Validation error

#### Example cURL
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepassword123"
  }'
```

---

### 3. Get Current User
**GET** `/auth/me`

Retrieve the current authenticated user's information.

#### Headers Required
```
Authorization: Bearer <your_jwt_token>
```

#### Response (200 OK)
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "johndoe",
  "full_name": "John Doe"
}
```

#### Error Responses
- **401 Unauthorized**: Invalid or expired token
- **404 Not Found**: User not found

#### Example cURL
```bash
curl -X GET http://localhost:8000/auth/me \
  -H "Authorization: Bearer <your_jwt_token>"
```

---

### 4. Verify Token
**POST** `/auth/verify-token`

Verify if a JWT token is valid and get user information.

#### Headers Required
```
Authorization: Bearer <your_jwt_token>
```

#### Response (200 OK)
```json
{
  "is_valid": true,
  "user_id": 1,
  "email": "user@example.com",
  "username": "johndoe"
}
```

#### Error Responses
- **401 Unauthorized**: Invalid or expired token
- **404 Not Found**: User not found

#### Example cURL
```bash
curl -X POST http://localhost:8000/auth/verify-token \
  -H "Authorization: Bearer <your_jwt_token>"
```

---

## JWT Token Usage

### Token Format
All tokens follow the standard JWT format with three parts separated by dots:
```
header.payload.signature
```

### Using Tokens in Requests
Include the token in the `Authorization` header:
```
Authorization: Bearer <token>
```

### Token Expiration
- Access tokens expire after **30 minutes** by default
- Upon expiration, users must login again to get a new token

### Token Claims
The JWT token includes the following claims:
- `user_id`: Unique user identifier
- `email`: User's email address
- `username`: User's username
- `exp`: Token expiration time (Unix timestamp)

---

## Security Considerations

### Password Requirements
- Minimum 6 characters
- Passwords are hashed using bcrypt before storage
- Never transmitted in plain text (always use HTTPS in production)

### Environment Variables
Create a `.env` file in the Backend directory:
```
SECRET_KEY=your-super-secret-key-here
OPENROUTER_API_KEY=your-openrouter-key
```

### Best Practices
1. Always use HTTPS in production
2. Change the `SECRET_KEY` to a strong random string
3. Store tokens securely on the client side (e.g., in memory or secure storage)
4. Never commit `.env` files to version control
5. Implement token refresh mechanism for better security

---

## Integration Examples

### JavaScript/React Example
```javascript
// Register
async function register() {
  const response = await fetch('http://localhost:8000/auth/register', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      email: 'user@example.com',
      username: 'johndoe',
      password: 'securepassword123',
      full_name: 'John Doe'
    })
  });
  const data = await response.json();
  localStorage.setItem('token', data.access_token);
}

// Login
async function login() {
  const response = await fetch('http://localhost:8000/auth/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      email: 'user@example.com',
      password: 'securepassword123'
    })
  });
  const data = await response.json();
  localStorage.setItem('token', data.access_token);
}

// Get current user
async function getCurrentUser() {
  const token = localStorage.getItem('token');
  const response = await fetch('http://localhost:8000/auth/me', {
    headers: { 'Authorization': `Bearer ${token}` }
  });
  return await response.json();
}
```

### Python/Requests Example
```python
import requests

BASE_URL = "http://localhost:8000/auth"

# Register
def register():
    response = requests.post(f"{BASE_URL}/register", json={
        "email": "user@example.com",
        "username": "johndoe",
        "password": "securepassword123",
        "full_name": "John Doe"
    })
    return response.json()

# Login
def login():
    response = requests.post(f"{BASE_URL}/login", json={
        "email": "user@example.com",
        "password": "securepassword123"
    })
    return response.json()

# Get current user
def get_current_user(token):
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(f"{BASE_URL}/me", headers=headers)
    return response.json()
```

---

## Testing

### Using FastAPI Swagger UI
1. Start the server: `python -m uvicorn app.main:app --reload`
2. Open browser: `http://localhost:8000/docs`
3. Use the Swagger UI to test all endpoints interactively

### Manual Testing with cURL
Refer to the "Example cURL" sections above for each endpoint.
