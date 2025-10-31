def userEntity(item)->dict:
    return{
        "id":str(item["_id"]),
        "firstname":item["firstname"],
        "lastname":item["lastname"],
        "username":item["username"],
        "email":item["email"],
        "password":item["password"]
    }
    
def usersEntity(items)->list:
    return [userEntity(item) for item in items]