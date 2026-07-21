
from fastapi import APIRouter
from auth.signup import signup
from auth.signin import signin

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/signup" , status_code=201)
async def signup_route(email: str, password: str, full_name: str):
    return signup(email, password, full_name)

@router.post("/signin" , status_code=200)
async def signin_route(email: str, password: str):
    return signin(email, password)