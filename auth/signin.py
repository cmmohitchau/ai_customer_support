import os
from datetime import datetime, timedelta, timezone
from typing import Any, Final, TypeAlias
from fastapi import HTTPException

import bcrypt
import jwt

from dotenv import load_dotenv
from sqlalchemy import Column

from core.db import SessionLocal
from core.model import User
from core.schemas import SigninRequest, SigninResponse

load_dotenv()

JwtValue: TypeAlias = str | int | float | bool | datetime

_secret = os.getenv("SECRET_KEY")
if _secret is None:
    raise RuntimeError("SECRET_KEY is not set.")

SECRET_KEY: Final[str] = _secret
ALGORITHM: Final[str] = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES: Final[int] = 60


def verify_password(password: str, hashed_password: Column[str]) -> bool:
    return bcrypt.checkpw(
        password.encode(),
        hashed_password.encode(),
    )


def create_access_token(data: dict[str, JwtValue | Column[str]]) -> str:
    payload: dict[str, Any] = dict(data)

    payload["exp"] = (
        datetime.now(timezone.utc)
        + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM,
    )


def signin(email: str, password: str) -> SigninResponse:
    db = SessionLocal()

    try:
        request = SigninRequest(
            email=email,
            password=password,
        )

        user = db.query(User).filter(User.email == request.email).first()

        if user is None:
            raise ValueError("Invalid email or password")

        if not verify_password(request.password, user.hashed_password):
            raise HTTPException(status_code=401, detail="Invalid email or password")

        token = create_access_token(
            {
                "sub": str(user.id),
                "email": user.email,
            }
        )

        return SigninResponse(
            message="Signin successful",
            access_token=token,
            token_type="bearer",
        )

    finally:
        db.close()