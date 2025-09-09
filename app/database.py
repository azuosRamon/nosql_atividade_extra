from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

client = "mongodb://mongo:27017"
database = "empresa"

async def init_db():
    global client, database
    client = AsyncIOMotorClient(settings.MONGO_URI)
    database = client.get_database()

def get_db():
    return database
