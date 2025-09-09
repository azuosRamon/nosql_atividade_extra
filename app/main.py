from fastapi import FastAPI, HTTPException, Query
from app.models import UserInCreate, UserInUpdate, UserInResponse
from app.crud import create_user, get_users, get_user_by_id, update_user, delete_user
from app.database import init_db

app = FastAPI()

@app.on_event("startup")
async def startup_db():
    await init_db()

@app.post("/users", response_model=UserInResponse, status_code=201)
async def create_user_endpoint(user: UserInCreate):
    try:
        return await create_user(user)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))

@app.get("/users", response_model=list[UserInResponse])
async def list_users(
    q: str = Query(None, min_length=1),
    min_age: int = Query(None, ge=0),
    max_age: int = Query(None, ge=0),
    is_active: bool = Query(None),
    skip: int = 0,
    limit: int = 10
):
    filters = {}
    if q:
        filters["name"] = {"$regex": q, "$options": "i"}
    if min_age is not None:
        filters["age"] = {"$gte": min_age}
    if max_age is not None:
        filters["age"] = {"$lte": max_age}
    if is_active is not None:
        filters["is_active"] = is_active

    return await get_users(skip, limit, filters)

@app.get("/users/{user_id}", response_model=UserInResponse)
async def get_user(user_id: str):
    try:
        return await get_user_by_id(user_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.put("/users/{user_id}", response_model=UserInResponse)
async def update_user_endpoint(user_id: str, user: UserInUpdate):
    try:
        return await update_user(user_id, user)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.delete("/users/{user_id}", status_code=204)
async def delete_user_endpoint(user_id: str):
    try:
        await delete_user(user_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
