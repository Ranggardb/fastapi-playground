from fastapi import APIRouter, Depends, Body, JSONResponse
from app.schemas.user_schema import UserCreate, UserLogin, UserResponse
from app.repositories.user_repository import UserRepository
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register", response_model=UserResponse)
async def register(user: UserCreate=Body(...)):
    print(user)
    return {"status": True, "data": [], "message": "User registered successfully"}
    service = AuthService(UserRepository())
    print(user)
    return
    return await service.register(user)

@router.post("/login")
async def login(user: UserLogin):
    service = AuthService(UserRepository())
    return await service.login(user.email, user.password)
