import bcrypt
from core.db import SessionLocal
from core.schemas import SignupRequest, SignupResponse
from core.model import User
db = SessionLocal()

def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")


def signup(email: str, password: str, full_name: str) -> SignupResponse:
    try:
        request = SignupRequest(
            email=email,
            password=password,
            full_name=full_name
        )

        existing_user = db.query(User).filter(User.email == request.email).first()
        if existing_user:
            raise ValueError("Email already exists")

        user = User(
            email=request.email,
            hashed_password=hash_password(request.password),
            full_name=request.full_name
        )

        db.add(user)
        db.commit()
        db.refresh(user)
        
    except Exception as e:
        db.rollback()
        raise ValueError(f"Invalid input data: {e}")

    return SignupResponse(
        message="User created successfully",
        user_id=user.id
    )

