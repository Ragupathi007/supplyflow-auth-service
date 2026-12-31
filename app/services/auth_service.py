from datetime import datetime, timedelta, timezone
from app.models.user import User
from sqlalchemy.orm import Session

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    hash_refresh_token,
    decode_refresh_token
)
from app.repositories.user_repository import (
    get_user_by_email,
    create_user
)

from app.repositories.refresh_token_repository import (
    create_refresh_token as save_refresh_token,
    get_refresh_token,
    revoke_refresh_token
)


# User Registration
def register_user(
    db: Session,
    email: str,
    full_name: str,
    password: str
):
    existing_user = get_user_by_email(db, email)

    if existing_user:
        raise ValueError("Email already registered")

    hashed_password = hash_password(password)

    new_user = create_user(
        db=db,
        email=email,
        full_name=full_name,
        hashed_password=hashed_password
    )

    return new_user


# User Login
def login_user(
    db: Session,
    email: str,
    password: str
):
    user = get_user_by_email(db, email)

    if not user:
        raise ValueError("Invalid email or password")

    if not verify_password(password, user.hashed_password):
        raise ValueError("Invalid email or password")

    if not user.is_active:
        raise ValueError("User account is inactive")

    # Generate access token
    access_token = create_access_token(
        data={"sub": str(user.id)}
    )

    # Generate refresh token
    refresh_token = create_refresh_token(
        data={"sub": str(user.id)}
    )

    # Store hashed refresh token in database
    save_refresh_token(
        db=db,
        user_id=user.id,
        token_hash=hash_refresh_token(refresh_token),
        expires_at=datetime.now(timezone.utc) + timedelta(days=7)
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

# Refresh Access Token
def refresh_user_token(
    db: Session,
    refresh_token: str
):
    # Verify JWT refresh token
    payload = decode_refresh_token(refresh_token)

    if payload is None:
        raise ValueError("Invalid refresh token")

    user_id = payload.get("sub")

    if user_id is None:
        raise ValueError("Invalid refresh token")

    try:
        user_id = int(user_id)
    except (ValueError, TypeError):
        raise ValueError("Invalid refresh token")

    # Find stored refresh token
    token_hash = hash_refresh_token(refresh_token)

    stored_token = get_refresh_token(
        db=db,
        token_hash=token_hash
    )

    if stored_token is None or stored_token.is_revoked:
        raise ValueError("Refresh token is invalid or revoked")

    if stored_token.user_id != user_id:
        raise ValueError("Invalid refresh token")

    if stored_token.expires_at <= datetime.now(timezone.utc):
        raise ValueError("Refresh token has expired")

    # Check user
    user = get_user_by_email(db, "") if False else None
    user = db.query(User).filter(User.id == user_id).first()

    if user is None or not user.is_active:
        raise ValueError("User not found or inactive")

    # Revoke old refresh token
    revoke_refresh_token(db, stored_token)

    # Generate new tokens
    new_access_token = create_access_token(
        data={"sub": str(user.id)}
    )

    new_refresh_token = create_refresh_token(
        data={"sub": str(user.id)}
    )

    # Save new refresh token hash
    save_refresh_token(
        db=db,
        user_id=user.id,
        token_hash=hash_refresh_token(new_refresh_token),
        expires_at=datetime.now(timezone.utc) + timedelta(days=7)
    )

    return {
        "access_token": new_access_token,
        "refresh_token": new_refresh_token,
        "token_type": "bearer"
    }


# User Logout
def logout_user(
    db: Session,
    refresh_token: str
):
    # Verify refresh token
    payload = decode_refresh_token(refresh_token)

    if payload is None:
        raise ValueError("Invalid refresh token")

    user_id = payload.get("sub")

    try:
        user_id = int(user_id)
    except (ValueError, TypeError):
        raise ValueError("Invalid refresh token")

    # Find stored refresh token
    token_hash = hash_refresh_token(refresh_token)

    stored_token = get_refresh_token(
        db=db,
        token_hash=token_hash
    )

    if stored_token is None:
        raise ValueError("Refresh token not found")

    if stored_token.is_revoked:
        raise ValueError("Refresh token already revoked")

    if stored_token.user_id != user_id:
        raise ValueError("Invalid refresh token")

    # Revoke refresh token
    revoke_refresh_token(db, stored_token)

    return {
        "message": "Logged out successfully"
    }