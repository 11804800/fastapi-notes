from typing import Optional
from pydantic import BaseModel, Field

class User(BaseModel):
    firstname: str
    lastname: str
    email: str
    username: str
    password: str
    profile: Optional[str] = None

class UserInDB(User):
    password:str

    
class Token(BaseModel):
    access_token:str
    token_type:str
    
class TokenDate(BaseModel):
    username:str | None
    