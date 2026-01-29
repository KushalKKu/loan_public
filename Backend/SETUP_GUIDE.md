# Authentication API Setup Guide

## Quick Start

### 1. Update Dependencies
Install the new required packages:

```bash
pip install -r requirements.txt
```

The following packages were added:
- `PyJWT` - JWT token creation and verification
- `bcrypt` - Password hashing
- `passlib` - Password hashing context management

### 2. Configure Environment Variables
Create a `.env` file in the Backend directory (or copy from `.env.example`):

```bash
cp .env.example .env
```

Then edit `.env` and update the `SECRET_KEY`:

```bash
# Generate a secure random key
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Add the generated key to your `.env`:
```
SECRET_KEY=your-generated-secure-key-here
```

### 3. Start the Server
```bash
cd Backend
python -m uvicorn app.main:app --reload
```

The API will be available at: `http://localhost:8000`

### 4. Access API Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## File Structure

```
Backend/
├── app/
│   ├── api/
│   │   ├── auth.py              # NEW: Authentication endpoints
│   │   └── chat.py              # Existing chat endpoints
│   ├── core/
│   │   ├── auth.py              # NEW: JWT and password utilities
│   │   └── config.py            # Updated with JWT config
│   ├── db/
│   │   ├── models.py            # Updated with user model
│   │   └── session.py           # Database session
│   └── main.py                  # Updated with auth router
├── AUTH_API_DOCS.md             # NEW: Complete API documentation
├── test_auth_api.py             # NEW: Test script
├── .env.example                 # NEW: Environment template
└── requirements.txt             # Updated with new dependencies
```

## API Endpoints Summary

### Authentication Endpoints
- **POST** `/auth/register` - Register new user
- **POST** `/auth/login` - Login user
- **GET** `/auth/me` - Get current user info
- **POST** `/auth/verify-token` - Verify JWT token

### Features Included
✅ User registration with validation
✅ Secure password hashing (bcrypt)
✅ JWT token-based authentication
✅ Email uniqueness validation
✅ Username uniqueness validation
✅ Token expiration (30 minutes default)
✅ Protected endpoints with token verification

## Testing the APIs

### Option 1: Using Swagger UI
1. Start the server
2. Open http://localhost:8000/docs
3. Use the interactive Swagger interface to test endpoints

### Option 2: Using the Test Script
```bash
cd Backend
python test_auth_api.py
```

This will run comprehensive tests including:
- User registration
- Duplicate registration handling
- User login
- Wrong password handling
- Getting current user info
- Token verification
- Input validation

### Option 3: Using cURL
See `AUTH_API_DOCS.md` for cURL examples for each endpoint.

## Key Features

### Password Security
- Passwords are hashed using bcrypt (not stored in plain text)
- Minimum 6 characters required
- Validator prevents weak passwords

### Token Management
- JWT tokens expire after 30 minutes
- Tokens include user_id, email, and username
- Automatic token validation on protected endpoints

### Input Validation
- Email format validation
- Username: alphanumeric, minimum 3 characters
- Password: minimum 6 characters
- Duplicate email/username prevention

## Security Best Practices

1. **Change SECRET_KEY in Production**
   ```python
   # Generate a secure key
   import secrets
   print(secrets.token_urlsafe(32))
   ```

2. **Use HTTPS in Production**
   - Always use HTTPS/TLS for token transmission
   - Never send tokens over HTTP

3. **Secure Token Storage**
   - Client side: Store in memory or secure HTTP-only cookies
   - Never store tokens in localStorage in production

4. **Token Refresh**
   - Consider implementing token refresh mechanism
   - Check expiration and refresh before API calls

5. **Database Security**
   - Use environment variables for sensitive data
   - Never commit `.env` file to version control
   - Implement database backups

## Integration with Chat API

The existing chat API can now use authenticated users:

```python
# Before: Used simple user_id
config = {"configurable": {"thread_id": input.user_id}}

# After: Can use authenticated user_id from JWT
headers = {"Authorization": f"Bearer {token}"}
# Verify token and get user_id
# Then use it in chat workflow
```

## Troubleshooting

### Issue: "SECRET_KEY not set"
**Solution**: Ensure `.env` file exists and has `SECRET_KEY` defined

### Issue: "Email already registered"
**Solution**: Use a different email or login with existing account

### Issue: "Invalid token"
**Solution**: Token may have expired. Login again to get a new token

### Issue: "CORS errors"
**Solution**: CORS is already configured to allow all origins in `main.py`

## Next Steps

1. Test all endpoints using Swagger UI or test script
2. Integrate with frontend (see AUTH_API_DOCS.md for examples)
3. Implement token refresh mechanism (optional)
4. Set up proper logging and monitoring
5. Deploy to production with secure SECRET_KEY

## Support

For detailed API documentation, see `AUTH_API_DOCS.md`
For integration examples, see the JavaScript and Python examples in the documentation.
