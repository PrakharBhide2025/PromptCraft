from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from bson import ObjectId
from app.core.config import settings   # ✅ CORRECT
from pymongo.errors import DuplicateKeyError  # ✅ Required import
global client, db, users_collection, prompts_collection, versions_collection #add

# Global variables for client and db
client: AsyncIOMotorClient = None
db: AsyncIOMotorDatabase = None
evaluation_collection = None
feedback_collection = None
users_collection = None  # ✅ Declare globally
prompts_collection = None  #added
versions_collection = None #added


class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)

    @classmethod
    def __modify_schema__(cls, field_schema):
        field_schema.update(type="string")


# ✅ Only one version of connect_to_mongo()
# async def connect_to_mongo():
#     global client, db, evaluation_collection, feedback_collection, users_collection

#     try:
#         print("✅ Connecting to:", settings.MONGO_URI)  # ✅ Add here
#         client = AsyncIOMotorClient(settings.MONGO_URI)
#         db = client.get_database(settings.MONGO_DB_NAME)

#         evaluation_collection = db.get_collection('evaluation')
#         feedback_collection = db.get_collection('feedback')
#         users_collection = db.get_collection('users')  # ✅ Include this

#         print("MongoDB connection established successfully.")
#     except Exception as e:
#         print(f"Error connecting to MongoDB: {e}")
#         raise e

async def connect_to_mongo():
    global client, db, users_collection, prompts_collection, versions_collection
    # client = AsyncIOMotorClient("mongodb://localhost:27017")
    client = AsyncIOMotorClient(settings.MONGO_URI)
    db = client.get_database(settings.MONGO_DB_NAME)
    # db = client["promptcraft"]
    users_collection = db["users"]
    prompts_collection = db["prompts"]#added
    versions_collection = db["prompt_versions"] #added

    print("MongoDB connected")

    # Optional: check for duplicates before creating index (for dev safety)
    pipeline = [
        {"$group": {"_id": "$email", "count": {"$sum": 1}}},
        {"$match": {"count": {"$gt": 1}}}
    ]
    duplicates = await users_collection.aggregate(pipeline).to_list(length=10)
    if duplicates:
        print("⚠️ Duplicate emails found. Index creation skipped. Fix these first:")
        for d in duplicates:
            print(d)
        return  # Prevent app from crashing in dev

    try:
        await users_collection.create_index("email", unique=True)
        print("✅ Unique index on email created")
    except DuplicateKeyError as e:
        print("❌ DuplicateKeyError during index creation:", str(e))
        raise e




# Initialize the database at FastAPI startup
async def init_db():
    await connect_to_mongo()


# Close MongoDB connection
async def close_db():
    global client
    if client:
        try:
            await client.close()
            print("MongoDB connection closed.")
        except Exception as e:
            print(f"Error closing MongoDB connection: {e}")
    else:
        print("MongoDB client was not initialized.")


# Getter for database
def get_db() -> AsyncIOMotorDatabase:
    return db

def get_database():
    return db
