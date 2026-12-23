# app/dependencies.py

from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from app.core.security import decode_token
from app.db.mongo import get_db
from bson import ObjectId

# OAuth2 token bearer scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")
from fastapi_limiter.depends import RateLimiter

# This dependency can now be reused across all routes
def rate_limit(times: int = 5, seconds: int = 60):
    return RateLimiter(times=times, seconds=seconds)
# Lazy import to avoid circular dependency
async def get_current_user(token: str = Depends(oauth2_scheme)):
    from app.db.mongo import users_collection  # Lazy import inside function to avoid circular import

    payload = await decode_token(token)
    user_id = payload.get("user_id")  # Get user_id from token payload
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    user = await users_collection.find_one({"_id": ObjectId(user_id)})  # Fetch the user
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user

# In app/dependencies.py
def require_admin(user):
    # Assuming you have a user object with a role attribute
    if user.role != 'admin':
        raise HTTPException(status_code=403, detail="Admin privileges required")
    return user

def get_db():
    return db

from app.db.mongo import get_database  # adjust path if needed
from fastapi import Depends

def get_mongo_db():
    return get_database()
