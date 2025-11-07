
# Fast Api Notes Backend

A RESTful API that enables users to authenticate, create, update, and delete notes. Supports image uploads for notes, leveraging FastAPI's powerful features. Provides secure authentication, efficient data storage with MongoDB, and seamless image handling for a complete note management solution.




## Tech Stack

FastApi, Mongodb, Jwt


## Features

- User get,Create,Update,delete.
- Note get,Create,Update,delete.
- Login/Signup using JWT authentication.
- Authenticated Routes.



## Models

**Users**
```bash 
class User(BaseModel):
    firstname: str
    lastname: str
    email: str
    username: str
    password: str
    profile: Optional[str] = None
```

- firstname: User's first name
- lastname: User's last name
- email: User's email address
- username: Unique username for login
- password: User password
- profile: Optional profile image path

**Notes**

```bash 
class Note(BaseModel):
    title:str
    desc:str
    important:bool
```
- title : notes title
- desc: notes descrition
- important : note is important (takes boolean)
## Environment Variables

To run this project, you will need to add the following environment variables to your .env file

`MONGODB_URI`

`SECRET_KEY`

`ACCESS_TOKEN_EXPIRE_MINUTES`

`ALOGRITHM`


## API Reference

#### Get all users

```http
  GET /users
```

**Headers**

```bash 
  Authorization: Bearer token
```

```bash 
[
  {
    "firstname": "John",
    "lastname": "Doe",
    "email": "john@example.com",
    "username": "johndoe",
    "profile": "path_or_url_to_profile_image"
  },
  ...
]
```

#### Get user

```http
  GET /users/me
```

**Headers**

```bash 
  Authorization: Bearer token
```

```bash 
  {
    "firstname": "John",
    "lastname": "Doe",
    "email": "john@example.com",
    "username": "johndoe",
    "profile": "path_or_url_to_profile_image"
  }
```
### User Signup

```http
  POST /users/signup
```

| Parameter | Type     | Description                |
| :-------- | :------- | :------------------------- |
| `firstname` | `string` | **Required** |
| `lastname` | `string` | **Required** |
| `email` | `string` | **Required** |
| `username` | `string` | **Required** |
| `password` | `string` | **Required** |

### User login

```http
  POST /users/login
```

| Parameter | Type     | Description                |
| :-------- | :------- | :------------------------- |
| `username` | `string` | **Required** |
| `password` | `string` | **Required** |

### Upload Profile Image

```http
  POST /users/upload/image
```

| Parameter | Type     | Description                |
| :-------- | :------- | :------------------------- |
| `image` | `file` | **Optional** |

#### Get notes

```http
  GET /notes
```

**Headers**

```bash 
  Authorization: Bearer token
```


**Response**
```bash 
[
    {
        "id": "6904a811ebbe266319a9cc23",
        "title": "i am a authenticated test",
        "desc": "i am also a authenticated test",
        "important": true,
        "user_id": "username"
    }
,...]
```

#### Get Notes By Id

```http
  GET /notes/:id
```

**Headers**

```bash 
  Authorization: Bearer token
```

| Parameter | Type     | Description                |
| :-------- | :------- | :------------------------- |
| `id` | `string` | **Required** note id |


**Response**
```bash 

    {
        "id": "6904a811ebbe266319a9cc23",
        "title": "i am a authenticated test",
        "desc": "i am also a authenticated test",
        "important": true,
        "user_id": "username"
    }

```

### Post Notes

```http
  POST /notes
```

**Headers**

```bash 
  Authorization: Bearer token
```

```bash 
{
  "title": "My New Note",
  "desc": "Details about the note",
  "important": true
}
```

**Response**
```bash 
{
  "id": "note_id",
  "title": "My New Note",
  "desc": "Details about the note",
  "important": true,
  "created_at": "timestamp",
  "updated_at": "timestamp"
}
```
### Put Note

```http
  POST /notes/:id
```

**Headers**

```bash 
  Authorization: Bearer token
```

| Parameter | Type     | Description                |
| :-------- | :------- | :------------------------- |
| `id` | `string` | **Required** note id |


```bash 
{
  "title": "My New Note",
  "desc": "Details about the note",
  "important": true
}
```

**Response**
```bash 
{
  "id": "note_id",
  "title": "My New Note",
  "desc": "Details about the note",
  "important": true,
  "created_at": "timestamp",
  "updated_at": "timestamp"
}
```


## Run Locally

Clone the project

```bash
  git clone https://github.com/11804800/fastapi-notes.git
```

Go to the project directory

```bash
  cd fastapi-notes
```

Install dependencies

```bash
 pip install -r requirements.txt
```

Start the server

```bash
  fastapi dev main.py
```

