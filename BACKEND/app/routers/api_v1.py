# # # from fastapi import APIRouter
# # # router = APIRouter()  # No await needed
# # # @router.get("/")
# # # async def read_root():
# # #     return {"message": "Hello from API v1"}

# # from fastapi import APIRouter
# # from app.api.v1.prompts.routes import router as prompt_router

# # router = APIRouter()

# # # You can keep this simple test route if you want:
# # @router.get("/")
# # async def read_root():
# #     return {"message": "Hello from API v1"}

# # # Include prompts router
# # router.include_router(prompt_router, prefix="/prompts", tags=["Prompts"])

# # # app/routers/prompt_routes.py
# # from app.schemas.prompt_schema import PromptSchema

# # router = APIRouter()

# # @router.post("/prompts/{prompt_id}/versions")
# # def save_prompt_version(prompt_id: str, payload: PromptSchema):
# #     print("Prompt content:", payload.input_text)
# #     print("Purpose:", payload.purpose)
    
# #     # You can store the prompt version here in MongoDB or wherever
# #     return {"message": "Prompt version saved", "data": payload.dict()}


# # # You can also include other routers here like:
# # # router.include_router(auth_router, prefix="/auth", tags=["Auth"])
# # # router.include_router(admin_router, prefix="/admin", tags=["Admin"])

# # app/routers/api_v1_router.py

# from fastapi import APIRouter
# from app.api.v1.prompts.routes import router as prompt_router

# router = APIRouter()

# @router.get("/")
# async def read_root():
#     return {"message": "Hello from API v1"}

# # Mount prompts router at /api/v1/prompts
# router.include_router(prompt_router, prefix="/prompts", tags=["Prompts"])

# # (Optional) You can also mount other routers later:
# # router.include_router(auth_router, prefix="/auth", tags=["Auth"])
# # router.include_router(admin_router, prefix="/admin", tags=["Admin"])

from fastapi import APIRouter
from app.api.v1.prompts.routes import router as prompt_router
from app.api.v1.llm.router import router as llm_router 

router = APIRouter()

@router.get("/")
async def read_root():
    return {"message": "Hello from API v1"}

# ✅ Mount the sub-routers
router.include_router(prompt_router, prefix="/prompts", tags=["Prompts"])
router.include_router(llm_router, prefix="/llm", tags=["LLM"])  # ✅ This is the fix



