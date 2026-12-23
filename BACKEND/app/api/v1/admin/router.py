# app/api/v1/admin/router.py

from typing import Optional, List
from fastapi import APIRouter, Depends, Query, HTTPException
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.dependencies.auth import has_role
from app.models.user import UserRole
from app.schemas.user import UserOut, UserRoleUpdate, UserStatusUpdate
from app.schemas.prompt import PromptOut
from app.models.prompt import PromptDB
from app.schemas.feedback import FeedbackOut
from app.db.mongo import users_collection  # ✅ FIXED missing import
router = APIRouter(prefix="/admin", tags=["admin"])  # ✅ FIXED: removed await
@router.get(
    "/users",
    response_model=List[UserOut],
    dependencies=[Depends(has_role(UserRole.ADMIN))]  # ✅ FIXED: added closing parentheses
)
async def list_users(
    skip: int = 0,
    limit: int = 50,
    role: Optional[UserRole] = Query(None),
    is_verified: Optional[bool] = Query(None),
    email_contains: Optional[str] = Query(None),
):
    query: dict = {}
    if role:
        query["role"] = role.value
    if is_verified is not None:
        query["is_verified"] = is_verified
    if email_contains:
        query["email"] = {"$regex": email_contains, "$options": "i"}

    cursor = users_collection.find(query)
    return await cursor.to_list(length=limit)
