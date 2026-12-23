# app/api/v1/users/routes.py

from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException
from app.dependencies import get_current_user, rate_limit
from app.api.v1.users.schemas import UserProfile, UserUpdate
from app.db.mongo import users_collection
from app.core.config import settings
from app.core.security import create_token, hash_password
from bson import ObjectId

router = APIRouter()


@router.get("/me", response_model=UserProfile)
async def get_me(user=Depends(get_current_user)):
    return UserProfile(id=str(user["_id"]), email=user["email"], is_verified=user["is_verified"], role=user["role"])


@router.put(
    "/me",
    response_model=UserProfile,
    dependencies=[Depends(rate_limit(times=5, seconds=60))]
)
async def update_me(data: UserUpdate, user=Depends(get_current_user)):
    update: dict = {}

    # If email changed, verify it's unique
    if data.email != user["email"]:
        existing_user = await users_collection.find_one({"email": data.email})
        if existing_user:
            raise HTTPException(status_code=400, detail="Email already in use")

        update.update({"email": data.email, "is_verified": False})

        # Send verification email (mocked)
        token = await create_token({"user_id": str(user["_id"])})
        verification_link = f"{settings.FRONTEND_URL}/verify-email?token={token}"
        print(f"[Mock Email] Send to {data.email}: {verification_link}")

    # Update other fields (if any in schema)
    if data.name:
        update["name"] = data.name

    if update:
        await users_collection.update_one({"_id": user["_id"]}, {"$set": update})

    updated = await users_collection.find_one({"_id": user["_id"]})
    return UserProfile(id=str(updated["_id"]), email=updated["email"], is_verified=updated["is_verified"], role=updated["role"])
