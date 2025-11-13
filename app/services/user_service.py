from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.user_repository import UserRepository
from app.schemas.user_schema import UserCreate

class UserService:
    def __init__(self):
        self.repo = UserRepository()

    async def list_users(self, session: AsyncSession):
        return await self.repo.get_all(session)

    async def create_user(self, session: AsyncSession, data: UserCreate):
        return await self.repo.create(session, data)
