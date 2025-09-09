from bson import ObjectId
from app.models import UserInCreate, UserInUpdate, UserInResponse
from app.database import get_db

db = get_db()

async def create_user(user: UserInCreate) -> UserInResponse:
    if await db.users.find_one({"email": user.email}):
        raise ValueError("Email already registered")
    user_dict = user.dict()
    result = await db.users.insert_one(user_dict)
    user_dict['id'] = str(result.inserted_id)
    return UserInResponse(**user_dict)

async def get_users(skip: int = 0, limit: int = 10, filters: dict = {}) -> list:
    users_cursor = db.users.find(filters).skip(skip).limit(limit).sort("name", 1)
    users = await users_cursor.to_list(length=limit)
    return [UserInResponse(**user) for user in users]

async def get_user_by_id(user_id: str) -> UserInResponse:
    user = await db.users.find_one({"_id": ObjectId(user_id)})
    if user is None:
        raise ValueError("User not found")
    return UserInResponse(id=str(user["_id"]), **user)

async def update_user(user_id: str, user_update: UserInUpdate) -> UserInResponse:
    user = await db.users.find_one_and_update(
        {"_id": ObjectId(user_id)},
        {"$set": user_update.dict(exclude_unset=True)},
        return_document=True
    )
    if user is None:
        raise ValueError("User not found")
    return UserInResponse(id=str(user["_id"]), **user)

async def delete_user(user_id: str) -> None:
    result = await db.users.delete_one({"_id": ObjectId(user_id)})
    if result.deleted_count == 0:
        raise ValueError("User not found")
