import os
import redis.asyncio as aioredis
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi_limiter import FastAPILimiter
from fastapi_limiter.depends import RateLimiter


async def init_rate_limiter(app: FastAPI):
    redis_url = os.getenv("REDIS_URL", "redis://localhost:6379")

    redis = aioredis.from_url(
        redis_url, encoding="utf8", decode_responses=True
    )
    await FastAPILimiter.init(redis)
    app.state.redis = redis


async def rate_limit_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=429,
        content={"detail": "Rate limit exceeded. Please try again later."}
    )

rate_limiter_dependency = RateLimiter

from fastapi import HTTPException
import redis
from redis.exceptions import ConnectionError

redis_client = None

async def init_rate_limiter(app):
    global redis_client
    try:
        redis_client = redis.StrictRedis(host="localhost", port=6379, db=0)
    except ConnectionError:
        raise HTTPException(status_code=500, detail="Unable to connect to Redis")

async def rate_limit_exception_handler(request, exc):
    return {"error": "Rate limit exceeded. Please try again later."}