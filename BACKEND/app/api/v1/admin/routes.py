from fastapi import APIRouter, Depends
from app.dependencies import require_admin
from app.db.mongo import users_collection, evaluation_collection, feedback_collection

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/metrics", summary="Get platform usage metrics", dependencies=[Depends(require_admin)])
async def get_metrics():
    total_users = await users_collection.count_documents({})
    verified_users = await users_collection.count_documents({"is_verified": True})
    total_submissions = await evaluation_collection.count_documents({})
    total_feedbacks = await feedback_collection.count_documents({})

    return {
        "total_users": total_users,
        "verified_users": verified_users,
        "prompt_submissions": total_submissions,
        "feedbacks": total_feedbacks,
    }
