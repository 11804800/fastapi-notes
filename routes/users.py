from typing import Union
from fastapi import APIRouter, Request, HTTPException, Depends,File,UploadFile
from models.users import User, UserInDB, Token
from schemas.users import userEntity, usersEntity
from fastapi.responses import JSONResponse
from config.db import conn
from jose import JWTError, jwt
from passlib.context import CryptContext
from datetime import datetime, timedelta
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from bson import ObjectId
from bson.errors import InvalidId
import os

# Constants
SECRET_KEY = "a-string-secret-at-least-256-bits-long" 
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Initialize
users = APIRouter()
oauth_2_scheme = OAuth2PasswordBearer(tokenUrl="token")
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")


# Utility functions
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_hashed_pwd(password: str) -> str:
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: timedelta):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    token = jwt.encode(to_encode,SECRET_KEY, algorithm=ALGORITHM)
    return token

def get_userdata(username: str):
    try:
        user = conn["fastapp"]["users"].find_one({"username": username})
        if user:
            return UserInDB(**user)
        return None
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))


def authenticate_user(username: str, password: str):
    user = get_userdata(username)
    if not user:
        return False
    if not verify_password(password, user.password):
        return False
    return user

def get_current_user(token: str = Depends(oauth_2_scheme)):
    try:
        payload = jwt.decode(token,SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid authentication")
        user = get_userdata(username)
        if user is None:
            raise HTTPException(status_code=404, detail="Unauthorized")
        return user
    except JWTError as e:
        raise HTTPException(status_code=401, detail=str(e))


def userSerialize(item)->dict:
    return{
        "firstname":item.firstname,
        "lastname":item.lastname,
        "username":item.username,
        "email":item.email,
        "password":item.password,
        "profile":item.profile
    }

@users.get("/me")
def read_users_me(current_user: UserInDB = Depends(get_current_user)):
    try:
        return JSONResponse(status_code=200,content={"user":userSerialize(current_user)})
    except Exception as e:
        return JSONResponse(status_code=500,content={"error":str(e)})


@users.get("/")
def get_user(request: Request):
    try:
        data = conn["fastapp"]["users"].find({})
        result = []
        for doc in data:
            result.append({
                "id": str(doc["_id"]),
                "username": doc["username"],
                "firstname": doc["firstname"],
                "lastname": doc["lastname"],
                "email": doc["email"],
                "profile":doc.get("profile","")
            })
        return JSONResponse(status_code=200, content={"data": result})
    except Exception as e:
        return JSONResponse(status_code=500, content={"errors": str(e)})


@users.post("/signup")
def post_user(request: Request, user: User):
    try:
        existing_user = conn["fastapp"]["users"].find_one({"username": user.username})
        if existing_user:
            raise HTTPException(status_code=400, detail="Username already exists")
        hashed_password = get_hashed_pwd(user.password)
        user_data = {
            "firstname": user.firstname,
            "lastname": user.lastname,
            "username": user.username,
            "email": user.email,
            "password": hashed_password
        }
        insert_one = conn["fastapp"]["users"].insert_one(dict(user_data))
        data = {
            "_id": insert_one.inserted_id,
            "firstname": user.firstname,
            "lastname": user.lastname,
            "username": user.username,
            "email": user.email,
            "password": hashed_password
        }
        return JSONResponse(status_code=201, content={"message": "Account Created", "data": userEntity(data)})
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})


@users.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=400,
            detail="Incorrect username or password"
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {"sub": user.username}
    access_token = create_access_token(
        data=payload,
        expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@users.put("/upload/image")
async def Update_image(image:UploadFile=File(...),current_user:UserInDB=Depends(get_current_user)):
    try:
        contents=await image.read()
        with open(f"uploaded_{image.filename}","wb") as f:
            f.write(contents)
        result = conn["fastapp"]["users"].update_one(
            {"username": current_user.username},
            {"$set": {"profile": image.filename}}
            )
        return JSONResponse(status_code=201,content={"message":image.filename})
    except Exception as e:
        return JSONResponse(status_code=500,content={"error":str(e)})

@users.delete("/")
def delete_user(request: Request):
    try:
        docs = conn["fastapp"]["users"].delete_many({})
        return JSONResponse(status_code=200, content={"message": "Deleted", "delete_count": docs.deleted_count})
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})


@users.delete("/{id}")
def delete_user_byid(request: Request, id: str):
    try:
        try:
            object_id = ObjectId(id)
        except InvalidId:
            return JSONResponse(status_code=400, content={"error": "Invalid ID format"})
        info = conn["fastapp"]["users"].delete_one({"_id": object_id})
        return JSONResponse(status_code=200, content={"message": "success"})
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})