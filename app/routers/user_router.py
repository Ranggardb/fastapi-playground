from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_session
from app.services.user_service import UserService
from app.schemas.user_schema import UserCreate, UserRead

router = APIRouter(prefix="/users", tags=["Users"])
service = UserService()

@router.get("/", response_model=list[UserRead])
async def list_users(session: AsyncSession = Depends(get_session)):
    return await service.list_users(session)

@router.post("/", response_model=UserRead)
async def create_user(data: UserCreate, session: AsyncSession = Depends(get_session)):
    return await service.create_user(session, data)
