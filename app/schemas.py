from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


# sending data to us
class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True

class PostCreate(PostBase):
    pass

# User Create Response Model
class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        orm_mode = True

# for response model
class Post(PostBase):
    id: int
    created_at: datetime
    owner_id: int
    owner: 'UserOut'

    class Config:
        orm_mode = True

class PostOut(BaseModel):
    Post : Post
    votes: int

# User schemas
class UserCreate(BaseModel):
    email: EmailStr
    password: str


# User Login Schema
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Token Schema
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[str] = None

class Vote(BaseModel):
    post_id: int
    dir: int = Field(le=1, ge=0) # 1 for upvote, 0 for remove vote