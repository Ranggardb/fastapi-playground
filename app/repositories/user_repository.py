from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user import User
from app.schemas.user_schema import UserCreate

class UserRepository:
    async def get_all(self, session: AsyncSession):
        result = await session.execute(select(User))
        return result.scalars().all()

    async def get_by_id(self, session: AsyncSession, user_id: int):
        result = await session.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()
    
    async def get_by_email(self, session: AsyncSession, user_email: str):
        result = await session.execute(select(User).where(User.email == user_email))
        return result.scalar_one_or_none()

    async def create(self, session: AsyncSession, user_data: UserCreate):
        user = User(**user_data.model_dump())
        session.add(user)
        await session.commit()
        await session.refresh(user)
        return user
