from pydantic import BaseModel, EmailStr, Field
from typing import Any, Optional

class UserCreate(BaseModel):
    email: EmailStr = Field(..., description="The email of the user")
    name: str = Field(..., description="The name of the user")
    password: str = Field(..., description="The password of the user")

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    status: bool
    data: Any
    message: Optional[str]

class UserRead(BaseModel):
    id: int
    email: EmailStr
    name: str

    class Config:
        from_attributes = True
