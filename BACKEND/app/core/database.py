from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings

client: AsyncIOMotorClient = None


def get_database():
    global client
    if not client:
        client = await AsyncIOMotorClient(settings.MONGODB_URI)
    return client[settings.MONGO_DB_NAME]
