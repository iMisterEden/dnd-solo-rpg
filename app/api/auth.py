from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import (
    clear_auth_cookie,
    create_access_token,
    get_current_user,
    hash_password,
    set_auth_cookie,
    verify_password,
)
from app.models.user import User
from app.schemas.auth import UserAuthRequest, UserOut

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
async def register(
    payload: UserAuthRequest,
    response: Response,
    db: AsyncSession = Depends(get_db),
) -> UserOut:
    """Create a new user account and issue an HttpOnly JWT cookie."""
    existing = await db.execute(select(User).where(User.username == payload.username))
    if existing.scalar_one_or_none() is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Пользователь с таким именем уже существует.",
        )

    user = User(
        username=payload.username,
        password_hash=hash_password(payload.password),
    )
    db.add(user)
    try:
        await db.commit()
    except IntegrityError as exc:
        await db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Пользователь с таким именем уже существует.",
        ) from exc

    await db.refresh(user)
    token = create_access_token(user.id)
    set_auth_cookie(response, token)
    return UserOut.model_validate(user)


@router.post("/login", response_model=UserOut)
async def login(
    payload: UserAuthRequest,
    response: Response,
    db: AsyncSession = Depends(get_db),
) -> UserOut:
    """Authenticate credentials and issue an HttpOnly JWT cookie."""
    result = await db.execute(select(User).where(User.username == payload.username))
    user = result.scalar_one_or_none()
    if user is None or not verify_password(payload.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверное имя пользователя или пароль.",
        )

    token = create_access_token(user.id)
    set_auth_cookie(response, token)
    return UserOut.model_validate(user)


@router.post("/logout")
async def logout(response: Response) -> dict[str, str]:
    """Clear the authentication cookie."""
    clear_auth_cookie(response)
    return {"status": "ok"}


@router.get("/me", response_model=UserOut)
async def get_me(current_user: User = Depends(get_current_user)) -> UserOut:
    """Return the currently authenticated user."""
    return UserOut.model_validate(current_user)
