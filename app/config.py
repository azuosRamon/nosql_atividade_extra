import os

class Settings:
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongo:27017")

settings = Settings()
