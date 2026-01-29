# Authentication API - Quick Reference Card

## 🚀 Getting Started (3 Steps)

### Step 1: Install & Setup
```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add a secure SECRET_KEY
```

### Step 2: Start Server
```bash
python -m uvicorn app.main:app --reload
```

### Step 3: Test APIs
- **Swagger UI**: http://localhost:8000/docs
- **Run Tests**: `python test_auth_api.py`

---

## 📝 API Endpoints Cheat Sheet

### 1. Register User
```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "johndoe",
    "password": "pass123456",
    "full_name": "John Doe"
  }'
```
**Response:**
```json
{
  "access_token": "eyJhbGc...",
  "token_type": "bearer",
  "user_id": 1,
  "email": "user@example.com",
  "username": "johndoe"
}
```

### 2. Login User
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "pass123456"
  }'
```
**Response:** Same as register (returns JWT token)

### 3. Get Current User
```bash
curl -X GET http://localhost:8000/auth/me \
  -H "Authorization: Bearer YOUR_TOKEN"
```
**Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "johndoe",
  "full_name": "John Doe"
}
```

### 4. Verify Token
```bash
curl -X POST http://localhost:8000/auth/verify-token \
  -H "Authorization: Bearer YOUR_TOKEN"
```
**Response:**
```json
{
  "is_valid": true,
  "user_id": 1,
  "email": "user@example.com",
  "username": "johndoe"
}
```

---

## 🔐 Input Requirements

| Field | Rules | Example |
|-------|-------|---------|
| **email** | Valid email format, unique | user@example.com |
| **username** | Alphanumeric, 3+ chars, unique | johndoe123 |
| **password** | 6+ characters | securepass123 |
| **full_name** | Optional | John Doe |

---

## 🎯 Common Tasks

### Get Token After Login
```python
response = requests.post('http://localhost:8000/auth/login', json={
    'email': 'user@example.com',
    'password': 'password123'
})
token = response.json()['access_token']
```

### Use Token in Requests
```python
headers = {'Authorization': f'Bearer {token}'}
response = requests.get('http://localhost:8000/auth/me', headers=headers)
```

### React/JavaScript
```javascript
const token = localStorage.getItem('token');
const response = await fetch('http://localhost:8000/auth/me', {
  headers: { 'Authorization': `Bearer ${token}` }
});
```

---

## ⚠️ Error Codes

| Code | Meaning | Solution |
|------|---------|----------|
| **201** | Registration successful | Continue with login |
| **200** | Request successful | All good! |
| **400** | Bad request | Check input format |
| **401** | Unauthorized | Invalid email/password or token |
| **403** | Forbidden | User account inactive |
| **404** | Not found | User doesn't exist |
| **422** | Validation error | Check input requirements |
| **500** | Server error | Check server logs |

---

## 🔑 Token Details

- **Format**: JWT (3 parts: header.payload.signature)
- **Expiration**: 30 minutes
- **How to use**: Add to Authorization header as `Bearer <token>`
- **Claims**: Contains user_id, email, username

---

## 📁 Files Reference

| File | Purpose |
|------|---------|
| `app/api/auth.py` | API endpoints |
| `app/core/auth.py` | JWT & password utilities |
| `app/db/models.py` | Database functions |
| `app/main.py` | App setup |
| `AUTH_API_DOCS.md` | Full documentation |
| `SETUP_GUIDE.md` | Setup instructions |
| `test_auth_api.py` | Test suite |

---

## 🚦 Quick Troubleshooting

**Q: "SECRET_KEY not found"**
- A: Create .env file with SECRET_KEY

**Q: "Email already registered"**
- A: Use different email or login with existing account

**Q: "Invalid token"**
- A: Token expired (30 min). Login again for new token

**Q: Can't connect to server**
- A: Make sure server is running: `python -m uvicorn app.main:app --reload`

---

## 📚 Additional Resources

- Full API docs: See `AUTH_API_DOCS.md`
- Setup instructions: See `SETUP_GUIDE.md`
- Implementation details: See `IMPLEMENTATION_SUMMARY.md`
- Swagger UI: http://localhost:8000/docs
- OpenAPI JSON: http://localhost:8000/openapi.json

---

## 🔒 Security Tips

✅ Change SECRET_KEY in production  
✅ Use HTTPS in production  
✅ Never commit .env to git  
✅ Store tokens securely on client  
✅ Implement token refresh (optional)

---

**Last Updated**: January 15, 2026
