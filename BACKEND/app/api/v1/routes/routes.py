# from fastapi import APIRouter, Depends, Request
# from pydantic import BaseModel
# from app.dependencies.auth import get_current_user

# router = APIRouter()

# class PromptCreateSchema(BaseModel):
#     input_text: str
#     purpose: str

# @router.post("/")
# async def create_prompt(prompt: PromptCreateSchema, request: Request, user=Depends(get_current_user)):
#     db = request.state.db
#     # Save prompt logic here (or just echo back for now)
#     return {"message": "Prompt received", "prompt": prompt, "user_id": user.id}

from bson import ObjectId  # Make sure to import this
from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel
from app.dependencies.auth import get_current_user

router = APIRouter()

class PromptCreateSchema(BaseModel):
    input_text: str
    purpose: str
    name: str = "User Prompt"
    description: str = "Prompt from frontend"
    tags: list = []
    prompt_metadata: dict = {}

@router.post("/")
async def create_prompt(prompt: PromptCreateSchema, request: Request, user=Depends(get_current_user)):
    db = request.state.db
    prompt_data = prompt.dict()
    prompt_data["user_id"] = str(user.id)  # Attach user info

    result = await db["prompts"].insert_one(prompt_data)
    return {"prompt_id": str(result.inserted_id)}  # ✅ this is what frontend expects

