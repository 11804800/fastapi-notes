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
def add_note(note:Note):
    try:
        inserted_note=conn["fastapp"]["notes"].insert_one(dict(note))
        note_entity_input = {
        "_id": inserted_note.inserted_id,
        "title": note.title,
        "desc": note.desc,
        "important": note.important
        }
        return noteEntity(note_entity_input)
    except Exception as e:
        return JSONResponse(status_code=500,content={"error":str(e)})


@note.get("/")
def get_notes(request:Request,current_user: UserInDB = Depends(get_current_user)):
    try:
        docs=conn["fastapp"]["notes"].find({})
        newDocs=[]
        for doc in docs:
            newDocs.append({
                "id":str(doc["_id"]),
                "title":doc["title"],
                "desc":doc["desc"],
                "important":doc["important"]
            })
        return JSONResponse(status_code=200,content={"data":newDocs})
    except Exception as e:
        return JSONResponse(status_code=500,content={"error":str(e)})


@note.get("/{id}")
def get_note_byid(request:Request,id:str):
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
def update_note_byid(request:Request,id:str,update_note:Note):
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
def delete_notes(request:Request):
    try:
        info=conn["fastapp"]["notes"].delete_many({})
        return JSONResponse(status_code=200,content={"status":"success","deleted_count": info.deleted_count})
    
    except Exception as e:
        return JSONResponse(status_code=500, content={"status": "error", "message": str(e)})
    
@note.delete("/{id}")
def delete_note_byid(request:Request,id:str):
    try:
        try:
            object_id=ObjectId(id)
        except InvalidId:
            return {"error":"Invalid ID format"}
        info=conn["fastapp"]["notes"].delete_one({"_id":object_id})
        return JSONResponse(status_code=200,content={"message":"deleted"})
    except Exception as e:
        return JSONResponse(status_code=500, content={"status": "error", "message": str(e)})