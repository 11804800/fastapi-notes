from models.notes import Note
from fastapi import APIRouter,Request,HTTPException,Depends
from config.db import conn
from schemas.notes import noteEntity,notesEntity
from bson import ObjectId
from bson.errors import InvalidId
from models.notes import Note
from fastapi.responses import JSONResponse
from routes.users import get_current_user
from models.users import UserInDB

note=APIRouter()

@note.post('/')
def add_note(note:Note,current_user: UserInDB = Depends(get_current_user)):
    try:
        newNote={
        "title": note.title,
        "desc": note.desc,
        "important": note.important,
        "user_id":current_user.username 
        }
        inserted_note=conn["fastapp"]["notes"].insert_one(dict(newNote))
        note_entity_input = {
        "_id": inserted_note.inserted_id,
        "title": note.title,
        "desc": note.desc,
        "important": note.important,
        "user_id":current_user.username
        }
        return noteEntity(note_entity_input)
    except Exception as e:
        return JSONResponse(status_code=500,content={"error":str(e)})


@note.get("/")
def get_notes(request:Request,current_user: UserInDB = Depends(get_current_user)):
    try:
        user_filter = {"user_id": current_user.username}
        docs=conn["fastapp"]["notes"].find(user_filter)
        newDocs=[]
        for doc in docs:
            newDocs.append({
                "id":str(doc["_id"]),
                "title":doc["title"],
                "desc":doc["desc"],
                "important":doc["important"],
                "user_id":current_user.username
            })
        return JSONResponse(status_code=200,content={"user":current_user.username,"data":newDocs})
    except Exception as e:
        return JSONResponse(status_code=500,content={"error":str(e)})


@note.get("/{id}")
def get_note_byid(request:Request,id:str,current_user: UserInDB = Depends(get_current_user)):
    try:
        try:
            object_id = ObjectId(id)
        except InvalidId:
            return {"error": "Invalid ID format"}
        
        docs=conn["fastapp"]["notes"].find_one({"_id":object_id})
        if not docs:
            raise HTTPException(status_code=404, detail="no result found")
        
        return {"data":noteEntity(docs)}
    except Exception as e:
        return JSONResponse(status_code=500,content={"error":str(e)})


@note.put("/{id}")
def update_note_byid(request:Request,id:str,update_note:Note,current_user:UserInDB= Depends(get_current_user)):
    try:
        try:
            object_id=ObjectId(id)
        except InvalidId:
            return {"error":"Invalid ID format"}
        
        result=conn["fastapp"]["notes"].update_one({"_id":object_id},{
            "$set":{
                "title":update_note.title,
                "desc":update_note.desc,
                "important":update_note.important
                }
            })
        if result.modified_count==0:
            raise HTTPException(status_code=404,detail="Note not found")
    
        return JSONResponse(status_code=200,content={"status":"success","message":"note updated"})
    
    except Exception as e:
        return JSONResponse(status_code=500, content={"status": "error", "message": str(e)})


    
@note.delete("/")
def delete_notes(request:Request,current_user:UserInDB=Depends(get_current_user)):
    try:
        info=conn["fastapp"]["notes"].delete_many({})
        return JSONResponse(status_code=200,content={"status":"success","deleted_count": info.deleted_count})
    
    except Exception as e:
        return JSONResponse(status_code=500, content={"status": "error", "message": str(e)})
    
@note.delete("/{id}")
def delete_note_byid(request:Request,id:str,current_user:UserInDB=Depends(get_current_user)):
    try:
        try:
            object_id=ObjectId(id)
        except InvalidId:
            return {"error":"Invalid ID format"}
        info=conn["fastapp"]["notes"].delete_one({"_id":object_id})
        return JSONResponse(status_code=200,content={"message":"deleted"})
    except Exception as e:
        return JSONResponse(status_code=500, content={"status": "error", "message": str(e)})