import jwt
from datetime import datetime, timedelta
from app.core.config import settings


def test_register_response_200(anon_client):
    payload = {
        "username": "string",
        "password": "string",
        "password_confirm": "string"
    }

    response = anon_client.post("/register", json=payload)
    assert response.status_code == 200
    assert response.json()["detail"] == "کاربر با موفقیت ثبت‌نام شد"


def test_register_response_409(anon_client):
    payload = {
        "username": "usertest",
        "password": "string",
        "password_confirm": "string"
    }

    response = anon_client.post("/register", json=payload)
    assert response.status_code == 409
    assert response.json()["detail"] == "نام کاربری از قبل وجود دارد"


def test_login_response_404(anon_client):
    payload = {
        "username": "notfounduser",
        "password": "notfounduser"
    }

    response = anon_client.post("/login", json=payload)
    assert response.status_code == 404
    assert response.json()["detail"] == "کاربر یافت نشد"


def test_login_response_400(anon_client):
    payload = {
        "username": "usertest",
        "password": "wrongpassword"
    }

    response = anon_client.post("/login", json=payload)
    assert response.status_code == 400
    assert response.json()["detail"] == "رمز عبور نامعتبر است"


def test_login_response_200(anon_client):
    payload = {
        "username": "usertest",
        "password": "1234"
    }

    response = anon_client.post("/login", json=payload)
    assert response.status_code == 200
    assert response.json()["detail"] == "کاربر با موفقیت وارد شد"


def test_logout_200(auth_client):
    response = auth_client.post("/logout")

    assert response.status_code == 200
    assert response.json()["detail"] == "کوکی ها با موفقیت حذف شدند"


def test_refresh_token_response_401(anon_client):
    response = anon_client.post("/refresh-token")

    assert response.status_code == 401
    assert response.json()["detail"] == "توکن به‌روزرسانی یافت نشد"


def test_refresh_token_response_200(auth_client):
    response = auth_client.post("/refresh-token")

    assert response.status_code == 200
    assert "access_token" in response.cookies
    assert response.json()["detail"] == "توکن دسترسی جدید ایجاد شد"


def test_refresh_token_invalid_response_401(anon_client):
    anon_client.cookies.set("refresh_token", "invalid_token")

    response = anon_client.post("/refresh-token")

    assert response.status_code == 401
    assert response.json()["detail"] == "توکن نامعتبر است"


def test_refresh_token_expired_response_401(anon_client):
    payload = {
        "user_id": 1,
        "type": "refresh",
        "exp": datetime.utcnow() - timedelta(minutes=5)
    }

    expired_token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm="HS256"
    )

    anon_client.cookies.set("refresh_token", expired_token)

    response = anon_client.post("/refresh-token")

    assert response.status_code == 401
    assert response.json()["detail"] == "توکن منقضی شده است"
