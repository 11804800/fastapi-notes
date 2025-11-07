def userEntity(item)->dict:
    profile_value = item["profile"] if "profile" in item else "default_value"
    return{
        "id":str(item["_id"]),
        "firstname":item["firstname"],
        "lastname":item["lastname"],
        "username":item["username"],
        "email":item["email"],
        "profile":profile_value
    }
    
def usersEntity(items)->list:
    return [userEntity(item) for item in items]