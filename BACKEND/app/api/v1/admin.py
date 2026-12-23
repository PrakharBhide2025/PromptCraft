from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from app.dependencies import get_current_user
from app.models.user import User
from app.models.prompt import Prompt
from app.schemas.prompt import PromptOut
from typing import List, Optional
from bson import ObjectId

router = await APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/dashboard", response_model=List[PromptOut])
async def get_all_prompts(
    search: Optional[str] = Query(None),
    tag: Optional[str] = Query(None),
    user_id: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
):
    if not current_user.is_admin:
        raise await HTTPException(status_code=403, detail="Admin access required")

    query: dict = {}
    if search:
        query["title"] = {"$regex": search, "$options": "i"}
    if tag:
        query["tags"] = tag
    if user_id:
        query["owner_id"] = await ObjectId(user_id)

    prompts = await Prompt find(query)
    return prompts
