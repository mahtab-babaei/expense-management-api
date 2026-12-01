from fastapi import APIRouter, Depends, HTTPException, status, Response
from app.users.schemas import UserLoginSchema, UserRegisterSchema
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.users.models import UserModel
from fastapi.responses import JSONResponse
from app.auth.jwt_auth import generate_access_token, generate_refresh_token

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
