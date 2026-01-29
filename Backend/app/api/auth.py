from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, validator
import re
from app.db.models import create_user, delete_user_by_email, get_user_by_email, get_user_by_username, get_user_by_id, get_all_users_from_db
from app.core.auth import (
    hash_password,
    verify_password,
    create_access_token,
    decode_token,
    TokenResponse,
)

router = APIRouter(prefix="/auth", tags=["auth"])
security = HTTPBearer()


def validate_email(email: str) -> bool:
    """Simple email validation"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


class UserRegister(BaseModel):
    email: str
    username: str
    password: str
    full_name: str = None

    @validator("email")
    def email_valid(cls, v):
        if not validate_email(v):
            raise ValueError("Invalid email address")
        return v

    @validator("username")
    def username_alphanumeric(cls, v):
        if not v.isalnum() or len(v) < 3:
            raise ValueError("Username must be alphanumeric and at least 3 characters long")
        return v

    @validator("password")
    def password_strong(cls, v):
        if len(v) < 6:
            raise ValueError("Password must be at least 6 characters long")
        return v


class UserLogin(BaseModel):
    email: str
    password: str

    @validator("email")
    def email_valid(cls, v):
        if not validate_email(v):
            raise ValueError("Invalid email address")
        return v


class UserResponse(BaseModel):
    id: int
    email: str
    username: str
    full_name: str = None


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserRegister):
    """
    Register a new user and return JWT token
    
    - **email**: User's email address (must be unique)
    - **username**: User's username (must be unique, alphanumeric, min 3 chars)
    - **password**: User's password (min 6 characters)
    - **full_name**: Optional user's full name
    
    Returns JWT access token for immediate authentication
    """
    # Check if email already exists
    existing_email = get_user_by_email(user_data.email)
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Check if username already exists
    existing_username = get_user_by_username(user_data.username)
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )
    
    # Hash password
    password_hash = hash_password(user_data.password)
    
    # Create user
    try:
        user = create_user(
            email=user_data.email,
            username=user_data.username,
            password_hash=password_hash,
            full_name=user_data.full_name
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating user: {str(e)}"
        )
    
    # Create JWT token
    token_data = {
        "user_id": user["id"],
        "email": user["email"],
        "username": user["username"]
    }
    access_token = create_access_token(token_data)
    
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user_id=user["id"],
        email=user["email"],
        username=user["username"]
    )

@router.delete("/{email}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(email: str):
    """
    Delete a user by email
    """
    success = delete_user_by_email(email)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return

@router.post("/login", response_model=TokenResponse)
async def login(user_data: UserLogin):
    """
    Login user and return JWT token
    
    - **email**: User's email address
    - **password**: User's password
    
    Returns JWT access token for authentication
    """
    # Get user by email
    user = get_user_by_email(user_data.email)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    # Verify password
    if not verify_password(user_data.password, user["password_hash"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    # Check if user is active
    if not user["is_active"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive"
        )
    
    # Create JWT token
    token_data = {
        "user_id": user["id"],
        "email": user["email"],
        "username": user["username"]
    }
    access_token = create_access_token(token_data)
    
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user_id=user["id"],
        email=user["email"],
        username=user["username"]
    )

@router.get("/all", response_model=list[UserResponse])
async def get_all_users():
    """
    Get a list of all users
    """
    # This function assumes you have a method to get all users
    users = get_all_users_from_db()  # You need to implement this function in your DB models
    return [
        UserResponse(
            id=user["id"],
            email=user["email"],
            username=user["username"],
            full_name=user["full_name"]
        )
        for user in users
    ]

@router.get("/me", response_model=UserResponse)
async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Get current authenticated user information
    
    Requires valid JWT token in Authorization header
    """
    token = credentials.credentials
    token_data = decode_token(token)
    
    if not token_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user = get_user_by_id(token_data.user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return UserResponse(
        id=user["id"],
        email=user["email"],
        username=user["username"],
        full_name=user["full_name"]
    )


@router.post("/verify-token")
async def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Verify if JWT token is valid
    
    Returns user info if token is valid
    """
    token = credentials.credentials
    token_data = decode_token(token)
    
    if not token_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )
    
    user = get_user_by_id(token_data.user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return {
        "is_valid": True,
        "user_id": user["id"],
        "email": user["email"],
        "username": user["username"]
    }
