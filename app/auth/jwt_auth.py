from fastapi import Request, Depends, HTTPException, status
from datetime import datetime, timedelta
from app.core.config import settings
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from app.core.database import get_db
import jwt
from app.users.models import UserModel
from app.i18n.dependencies import get_current_translator
from typing import Callable

security = HTTPBearer()


def generate_access_token(user_id: int, expires_in: int = 900) -> str:
    now = datetime.utcnow()

    payload = {
        "type": "access",
        "user_id": user_id,
        "iat": now,
        "exp": now + timedelta(seconds=expires_in)
    }

    return jwt.encode(payload, settings.JWT_SECRET_KEY, algorithm="HS256")


def generate_refresh_token(user_id: int, expires_in: int = 3600 * 24) -> str:
    now = datetime.utcnow()

    payload = {
        "type": "refresh",
        "user_id": user_id,
        "iat": now,
        "exp": now + timedelta(seconds=expires_in)
    }

    return jwt.encode(payload, settings.JWT_SECRET_KEY, algorithm="HS256")


def get_authenticated_user(
    request: Request,
    db: Session = Depends(get_db),
    translate: Callable[[str], str] = Depends(get_current_translator)
):
    access_token = request.cookies.get("access_token")

    if not access_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=translate("Access token missing"),
        )

    try:
        payload = jwt.decode(
            access_token, settings.JWT_SECRET_KEY, algorithms=["HS256"]
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=translate("Token has expired")
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=translate("Invalid token")
        )

    user_id = payload.get("user_id")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=translate("user_id is missing")
        )

    if payload.get("type") != "access":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=translate("Invalid token type")
        )

    user_obj = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user_obj:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=translate("User not found")
        )

    return user_obj
