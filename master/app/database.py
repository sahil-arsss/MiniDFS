from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings


class MongoDB:
    client: AsyncIOMotorClient | None = None
    database = None


mongodb = MongoDB()


async def connect_to_mongo():
    mongodb.client = AsyncIOMotorClient(settings.MONGO_URL)
    mongodb.database = mongodb.client[settings.DATABASE_NAME]

    await mongodb.client.admin.command("ping")
    print("Connected to MongoDB successfully")


async def close_mongo_connection():
    if mongodb.client:
        mongodb.client.close()
        print("MongoDB connection closed")


def get_database():
    if mongodb.database is None:
        raise RuntimeError("Database is not connected")
    return mongodb.database