from pydantic import BaseModel, EmailStr


class UserProfile(BaseModel):
    id: str
    email: EmailStr
    is_verified: bool


class UserUpdate(BaseModel):
    email: EmailStr
