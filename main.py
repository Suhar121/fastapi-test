from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# Request body model
class User(BaseModel):
    name: str
    age: int


# GET endpoint
@app.get("/")
def home():
    return {
        "message": "FastAPI is working!"
    }


# GET endpoint with parameter
@app.get("/user/{user_id}")
def get_user(user_id: int):
    return {
        "user_id": user_id
    }


# POST endpoint
@app.post("/create-user")
def create_user(user: User):
    return {
        "message": "User created",
        "data": user
    }
