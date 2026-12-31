from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.dependencies import get_current_user
from app.schemas.auth import RefreshTokenRequest
from app.services.auth_service import refresh_user_token
from app.services.auth_service import logout_user
from app.core.database import get_db

from app.schemas.auth import (
    UserRegister,
    UserResponse,
    UserLogin,
    TokenResponse
)

from app.services.auth_service import (
    register_user,
    login_user
)

router = APIRouter()


# User Registration
@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register(
    user_data: UserRegister,
    db: Session = Depends(get_db)
):
    try:
        new_user = register_user(
            db=db,
            email=user_data.email,
            full_name=user_data.full_name,
            password=user_data.password
        )

        return new_user

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )


# User Login
@router.post(
    "/login",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK
)
def login(
    user_data: UserLogin,
    db: Session = Depends(get_db)
):
    try:
        return login_user(
            db=db,
            email=user_data.email,
            password=user_data.password
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(error)
        )

@router.get(
    "/me",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
def get_me(
    current_user: UserResponse = Depends(get_current_user)
):
    return current_user



# Refresh Token
@router.post(
    "/refresh",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK
)
def refresh_token(
    token_data: RefreshTokenRequest,
    db: Session = Depends(get_db)
):
    try:
        return refresh_user_token(
            db=db,
            refresh_token=token_data.refresh_token
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(error)
        )

# User Logout
@router.post(
    "/logout",
    status_code=status.HTTP_200_OK
)
def logout(
    token_data: RefreshTokenRequest,
    db: Session = Depends(get_db)
):
    try:
        return logout_user(
            db=db,
            refresh_token=token_data.refresh_token
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(error)
        )
