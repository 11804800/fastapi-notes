from typing import Union

from fastapi import FastAPI,Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from routes.notes import note
from routes.users import users

app = FastAPI()
app.mount("/static",StaticFiles(directory="static"),name="static")   
templates=Jinja2Templates(directory="templates")


@app.get("/")
def get_home(request:Request):
    return templates.TemplateResponse("index.html",{"request":request})
    
@app.get("/health")
def get_health(request:Request):
    return {"health":"ok"}

app.include_router(note,prefix="/notes")
app.include_router(users,prefix="/users")
