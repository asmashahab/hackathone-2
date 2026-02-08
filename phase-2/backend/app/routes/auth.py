"""Authentication routes for signup, signin, and signout."""

from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from app.models.user import User
from app.utils.database import get_session
from app.utils.password import hash_password, verify_password
from app.utils.jwt import create_jwt_token
from app.utils.validators import (
    SignUpRequest,
    SignInRequest,
    AuthResponse,
    UserResponse,
    MessageResponse
)
from app.utils.errors import ValidationError, UnauthorizedError, ConflictError

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/signup", response_model=AuthResponse)
async def signup(
    request: SignUpRequest,
    session: Session = Depends(get_session)
):
    """
    Create new user account.

    Args:
        request: Sign up request with email, password, and optional name
        session: Database session

    Returns:
        AuthResponse with user data and JWT token

    Raises:
        ConflictError: If email already exists
    """
    # Check if email already exists
    statement = select(User).where(User.email == request.email)
    existing_user = session.exec(statement).first()

    if existing_user:
        raise ConflictError("Email already registered", field="email")

    # Hash password
    password_hash = hash_password(request.password)

    # Create user
    user = User(
        email=request.email,
        name=request.name,
        password_hash=password_hash
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    # Generate JWT token
    token = create_jwt_token(str(user.id), user.email)

    # Return user and token
    user_response = UserResponse(
        id=str(user.id),
        email=user.email,
        name=user.name,
        created_at=user.created_at
    )

    return AuthResponse(user=user_response, token=token)


@router.post("/signin", response_model=AuthResponse)
async def signin(
    request: SignInRequest,
    session: Session = Depends(get_session)
):
    """
    Sign in and get JWT token.

    Args:
        request: Sign in request with email and password
        session: Database session

    Returns:
        AuthResponse with user data and JWT token

    Raises:
        UnauthorizedError: If credentials are invalid
    """
    # Find user by email
    statement = select(User).where(User.email == request.email)
    user = session.exec(statement).first()

    if not user:
        raise UnauthorizedError("Invalid email or password")

    # Verify password
    if not verify_password(request.password, user.password_hash):
        raise UnauthorizedError("Invalid email or password")

    # Generate JWT token
    token = create_jwt_token(str(user.id), user.email)

    # Return user and token
    user_response = UserResponse(
        id=str(user.id),
        email=user.email,
        name=user.name,
        created_at=user.created_at
    )

    return AuthResponse(user=user_response, token=token)


@router.post("/signout", response_model=MessageResponse)
async def signout():
    """
    Sign out user.

    Note: Since we're using JWT tokens, signout is handled client-side
    by removing the token. This endpoint exists for API completeness.

    Returns:
        Success message
    """
    return MessageResponse(message="Successfully signed out")
