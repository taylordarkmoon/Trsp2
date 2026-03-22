from typing import Optional
from pydantic import BaseModel, Field, EmailStr

class TokenData(BaseModel):
    id: str | None = None

class Login(BaseModel):
    name: str 
    password: str 

class Registration(BaseModel):

    name: str = Field(min_length=3, max_length=35)
    password: str = Field(min_length=3, max_length=35)
    email: EmailStr
