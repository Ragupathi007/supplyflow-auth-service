from sqlalchemy.orm import Session

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)

from app.repositories.user_repository import (
    get_user_by_email,
    create_user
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

    access_token = create_access_token(
        data={"sub": str(user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }