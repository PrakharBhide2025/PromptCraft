# from fastapi import APIRouter, Depends, HTTPException, Request
# from pydantic import BaseModel
# from typing import Optional, Dict, Literal
# from bson import ObjectId
# from motor.motor_asyncio import AsyncIOMotorDatabase
# from datetime import datetime

# from app.integrations.llm_clients import get_llm_client
# from app.services.token_tracker import track_token_usage
# from app.dependencies import get_mongo_db  # Make sure this is defined properly

# router = APIRouter(prefix="/llm", tags=["llm"])

# class LLMGenerateRequest(BaseModel):
#     prompt_id: str  # Should be valid ObjectId as str
#     model_name: str
#     provider: Literal["openai", "huggingface"]
#     llm_parameters: Optional[Dict] = {}

# class LLMGenerateResponse(BaseModel):
#     llm_response_log_id: str
#     generated_text: str
#     token_usage: Dict[str, int]

# @router.post("/generate", response_model=LLMGenerateResponse)
# async def generate_llm(
#     request: Request,
#     body: LLMGenerateRequest,
#     db: AsyncIOMotorDatabase = Depends(get_mongo_db)
# ):
#     user_id = request.state.user_id

#     prompt = await db.prompts.find_one({"_id": ObjectId(body.prompt_id)})
#     if not prompt:
#         raise HTTPException(status_code=404, detail="Prompt not found")

#     client = get_llm_client(
#         provider=body.provider,
#         openai_api_key="OPENAI_KEY",
#         hf_api_token="HF_TOKEN",
#         hf_endpoint="HF_ENDPOINT_URL"
#     )

#     try:
#         call_res = await client.generate_text(
#             prompt["content"],
#             body.model_name,
#             **body.llm_parameters
#         )
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

#     res_doc = {
#         "prompt_id": ObjectId(body.prompt_id),
#         "user_id": ObjectId(user_id),
#         "model_name": body.model_name,
#         "provider": body.provider,
#         "input_prompt_content": prompt["content"],
#         "generated_output": call_res["text"],
#         "token_usage": {
#             "prompt_tokens": call_res.get("prompt_tokens", 0),
#             "completion_tokens": call_res.get("completion_tokens", 0),
#             "total_tokens": call_res.get("total_tokens", 0),
#         },
#         "timestamp": datetime.utcnow()
#     }

#     result = await db.LLMResponseLog.insert_one(res_doc)
#     llm_response_log_id = result.inserted_id

#     await track_token_usage(db, {
#         **call_res,
#         "model_name": body.model_name,
#         "user_id": ObjectId(user_id),
#         "prompt_id": ObjectId(body.prompt_id),
#         "llm_response_log_id": llm_response_log_id
#     })

#     return LLMGenerateResponse(
#         llm_response_log_id=str(llm_response_log_id),
#         generated_text=call_res["text"],
#         token_usage=res_doc["token_usage"]
#     )

from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import BaseModel
from typing import Optional, Dict, Literal
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from datetime import datetime
import os

from app.integrations.llm_clients import get_llm_client
from app.services.token_tracker import track_token_usage
from app.dependencies import get_mongo_db  # DB dependency

router = APIRouter(prefix="/llm", tags=["llm"])

# ---------- Schemas ----------
class LLMGenerateRequest(BaseModel):
    prompt_id: str  # Must be a valid ObjectId string
    model_name: str
    provider: Literal["openai", "huggingface"]
    llm_parameters: Optional[Dict] = {}

class LLMGenerateResponse(BaseModel):
    llm_response_log_id: str
    generated_text: str
    token_usage: Dict[str, int]

# ---------- Route ----------
@router.post("/generate", response_model=LLMGenerateResponse)
async def generate_llm(
    request: Request,
    body: LLMGenerateRequest,
    db: AsyncIOMotorDatabase = Depends(get_mongo_db)
):
    # ✅ Ensure user_id is set by middleware
    user_id = request.state.user_id

    # ✅ Fetch the prompt using ID
    try:
        prompt = await db.prompts.find_one({"_id": ObjectId(body.prompt_id)})
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid prompt ID format")

    if not prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")

    prompt_text = prompt.get("input_text")
    if not prompt_text:
        raise HTTPException(status_code=500, detail="Prompt is missing input_text")

    # ✅ Initialize client
    client = get_llm_client(
        provider=body.provider,
        openai_api_key=os.getenv("OPENAI_API_KEY"),
        hf_api_token=os.getenv("HF_TOKEN"),
        hf_endpoint=os.getenv("HF_ENDPOINT_URL")
    )

    # ✅ Generate output from LLM
    try:
        call_res = await client.generate_text(
            prompt_text,
            body.model_name,
            **body.llm_parameters
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"LLM call failed: {str(e)}")

    # ✅ Build log document
    res_doc = {
        "prompt_id": ObjectId(body.prompt_id),
        "user_id": ObjectId(user_id),
        "model_name": body.model_name,
        "provider": body.provider,
        "input_prompt_content": prompt_text,
        "generated_output": call_res["text"],
        "token_usage": {
            "prompt_tokens": call_res.get("prompt_tokens", 0),
            "completion_tokens": call_res.get("completion_tokens", 0),
            "total_tokens": call_res.get("total_tokens", 0),
        },
        "timestamp": datetime.utcnow()
    }

    result = await db.LLMResponseLog.insert_one(res_doc)
    llm_response_log_id = result.inserted_id

    # ✅ Token usage analytics
    await track_token_usage(db, {
        **call_res,
        "model_name": body.model_name,
        "user_id": ObjectId(user_id),
        "prompt_id": ObjectId(body.prompt_id),
        "llm_response_log_id": llm_response_log_id
    })

    # ✅ Return response to frontend
    return LLMGenerateResponse(
        llm_response_log_id=str(llm_response_log_id),
        generated_text=call_res["text"],
        token_usage=res_doc["token_usage"]
    )
