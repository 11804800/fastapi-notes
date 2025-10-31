from pydantic import BaseModel

class User(BaseModel):
    firstname:str
    lastname:str
    email:str
    username:str
    password:str
    
class UserInDB(User):
    password: str
    
class Token(BaseModel):
    access_token:str
    token_type:str
    
class TokenDate(BaseModel):
    username:str | None
    