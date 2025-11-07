from typing import Union
from dotenv import load_dotenv
from fastapi import FastAPI,Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from routes.notes import note
from routes.users import users
import os
from starlette.middleware.cors import CORSMiddleware


load_dotenv()

mongodb_uri = os.getenv("MONGODB_URI")

app = FastAPI()
app.mount("/static",StaticFiles(directory="static"),name="static")   
templates=Jinja2Templates(directory="templates")


origins=[
    "http://localhost:3000",
    "http://localhost:3001"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,           
    allow_credentials=True,           
    allow_methods=["*"],              
    allow_headers=["*"],
)

@app.get("/")
def get_home(request:Request):
    return templates.TemplateResponse("index.html",{"request":request})
    
@app.get("/health")
def get_health(request:Request):
    return {"health":"ok"}

app.include_router(note,prefix="/notes")
app.include_router(users,prefix="/users")
