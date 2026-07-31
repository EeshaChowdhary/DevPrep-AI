from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password, create_access_token
from app.models.user import User
from app.repositories.user_repo import (
    get_user_by_email,
    get_user_by_username,
    create_user,
)


class AuthError(Exception):
    """Raised for any auth failure the route layer should turn into a 4xx response."""
    pass


def register_user(db: Session, email: str, username: str, password: str) -> User:
    if get_user_by_email(db, email) is not None:
        raise AuthError("Email already registered")
    if get_user_by_username(db, username) is not None:
        raise AuthError("Username already taken")

    hashed = hash_password(password)
    return create_user(db, email=email, username=username, hashed_password=hashed)


def authenticate_user(db: Session, email: str, password: str) -> User:
    user = get_user_by_email(db, email)
    if user is None or not verify_password(password, user.hashed_password):
        raise AuthError("Incorrect email or password")
    return user


def issue_token_for_user(user: User) -> str:
    return create_access_token(subject=str(user.id))
