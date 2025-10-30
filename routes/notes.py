from models.notes import Note
from fastapi import APIRouter,Request,HTTPException
from config.db import conn
from schemas.notes import noteEntity,notesEntity
from bson import ObjectId
from bson.errors import InvalidId

note=APIRouter()

@note.post('/')
def add_note(note:Note):
    inserted_note=conn["fastapp"]["notes"].insert_one(dict(note))
    note_entity_input = {
    "_id": inserted_note.inserted_id,
    "title": note.title,
    "desc": note.desc,
    "important": note.important
    }
    return noteEntity(note_entity_input)


@note.get("/")
def get_notes(request:Request):
    docs=conn["fastapp"]["notes"].find({})
    newDocs=[]
    for doc in docs:
        newDocs.append({
            "id":str(doc["_id"]),
            "title":doc["title"],
            "desc":doc["desc"],
            "important":doc["important"]
        })
    return {"newdocs":newDocs}


@note.get("/{id}")
def get_note_byid(request:Request,id:str):
    try:
        object_id = ObjectId(id)
    except InvalidId:
        return {"error": "Invalid ID format"}
    
    docs=conn["fastapp"]["notes"].find_one({"_id":object_id})
    if not docs:
        raise HTTPException(status_code=404, detail="Note not found")
    
    print(docs)
    return {"data":noteEntity(docs)}

@note.delete("/")
def delete_notes(request:Request):
    info=conn["fastapp"]["notes"].delete_many({})
    return {"deleted_count": info.deleted_count}
    