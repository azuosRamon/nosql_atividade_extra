from pydantic import BaseModel, EmailStr
from bson import ObjectId

class UserBase(BaseModel):
    name: str
    email: EmailStr
    age: int
    is_active: bool

    class Config:
        orm_mode = True

class UserInCreate(UserBase):
    pass

class UserInResponse(UserBase):
    id: str

    class Config:
        json_encoders = {
            ObjectId: str
        }

class UserInUpdate(UserBase):
    pass
