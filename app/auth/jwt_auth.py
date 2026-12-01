from datetime import datetime, timedelta
from app.core.config import settings
from fastapi.security import HTTPBearer
import jwt

security = HTTPBearer()


def generate_access_token(user_id: int, expires_in: int = 3600) -> str:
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
