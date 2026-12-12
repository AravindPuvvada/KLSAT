
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.user import UserCreate, UserLogin, UserResponse
from app.schemas.token import TokenResponse
from app.services.user_service import (
    UserService,
    EmailAlreadyRegisteredError
)
from app.core.security import create_access_token


router = APIRouter(prefix="/auth", tags=["Authentication"])


# Register a new user
@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user(
    payload: UserCreate,
    db: Session = Depends(get_db)
):
    try:
        return UserService(db).register_user(
            email=payload.email,
            password=payload.password,
            phone_number=payload.phone_number,
            gender=payload.gender
        )

    except EmailAlreadyRegisteredError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc)
        ) from exc


# Authenticate user and generate JWT
@router.post(
    "/login",
    response_model=TokenResponse
)
def login_user(
    payload: UserLogin,
    db: Session = Depends(get_db)
):
    user = UserService(db).authenticate_user(
        email=payload.email,
        password=payload.password
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    access_token = create_access_token(user.user_id)

    return TokenResponse(access_token=access_token)
