from typing import Optional
from pydantic import BaseModel, Field, EmailStr


class UserCreate(BaseModel):
    name: str = Field(min_length=3, max_length=35)
    email: EmailStr
    age: Optional[int] = Field(None, gt=0, lt=120)
    is_subscribed: Optional[bool] = None
