from sqlalchemy.orm import Session

from app.repositories.user_repository import (
    get_user_by_email,
    create_user
)
from app.core.security import hash_password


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