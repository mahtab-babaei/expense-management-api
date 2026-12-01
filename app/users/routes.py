from fastapi import APIRouter, Depends, HTTPException, status, Response, Request
from app.users.schemas import UserLoginSchema, UserRegisterSchema
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.users.models import UserModel
from fastapi.responses import JSONResponse
from app.auth.jwt_auth import generate_access_token, generate_refresh_token
import jwt
from app.core.config import settings

router = APIRouter(tags=["users"])


@router.post("/register")
async def user_register(request: UserRegisterSchema, db: Session = Depends(get_db)):
    if db.query(UserModel).filter_by(username=request.username.lower()).first():
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="username already exists"
        )

    user_obj = UserModel(username=request.username.lower())
    user_obj.set_password(request.password)

    db.add(user_obj)
    db.commit()

    return JSONResponse(content={"detail": "user registered successfully"})


@router.post("/login")
async def user_login(request: UserLoginSchema, response: Response, db: Session = Depends(get_db)):
    user_obj = db.query(UserModel).filter_by(
        username=request.username.lower()).first()

    if not user_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="user not found")

    if not user_obj.verify_password(request.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="invalid password")

    access_token = generate_access_token(user_obj.id)
    refresh_token = generate_refresh_token(user_obj.id)

    response.set_cookie(key="access_token", value=access_token,
                        httponly=True, secure=False, samesite="lax", max_age=3600)
    response.set_cookie(key="refresh_token", value=refresh_token,
                        httponly=True, secure=False, samesite="lax", max_age=3600*24)

    return {"detail": "user logged in successfuly"}


@router.post("/refresh-token")
async def user_refresh_token(
    request: Request,
    response: Response,
    db: Session = Depends(get_db)
):
    refresh_token = request.cookies.get("refresh_token")

    if not refresh_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token missing",
        )

    try:
        payload = jwt.decode(
            refresh_token, settings.JWT_SECRET_KEY, algorithms=["HS256"]
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Token has expired"
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
        )

    user_id = payload.get("user_id")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="user_id is missing"
        )

    if payload.get("type") != "refresh":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token type"
        )

    user_obj = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user_obj:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")

    access_token = generate_access_token(user_id)

    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=3600,
    )

    return {"detail": "new access token generated successfully"}


@router.post("/logout")
async def user_logout(response: Response):
    response.delete_cookie(key="access_token")
    response.delete_cookie(key="refresh_token")
    return {"detail": "Cookies has been deleted successfully"}
