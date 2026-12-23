from pydantic import BaseModel, EmailStr
from enum import Enum


class Role(str, Enum):
    USER = "user"
    ADMIN = "admin"


class AdminUserOut(BaseModel):
    id: str
    name: str
    email: EmailStr
    role: Role
