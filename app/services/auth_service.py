from datetime import timedelta
from fastapi import HTTPException, status
from app.core.security import verify_password, get_password_hash, create_access_token
from app.repositories.user_repository import UserRepository

class AuthService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    async def register(self, user_data):
        existing = await self.repo.get_by_email(user_data.email)
        if existing:
            raise HTTPException(status_code=400, detail="Email already registered")

        user_data.password = get_password_hash(user_data.password)
        return await self.repo.create(user_data)

    async def login(self, email: str, password: str):
        user = await self.repo.get_by_email(email)
        if not user or not verify_password(password, user.password):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

        token = create_access_token({"sub": user.email}, expires_delta=timedelta(minutes=60))
        return {"access_token": token, "token_type": "bearer"}
