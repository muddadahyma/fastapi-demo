from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# -------------------------
# Pydantic Models
# -------------------------
class User(BaseModel):
    name: str
    age: int

class UserUpdate(BaseModel):
    name: str | None = None
    age: int | None = None

# -------------------------
# In-memory database
# -------------------------
users = {}

# -------------------------
# CREATE - POST
# -------------------------
@app.post("/users/{user_id}")
def create_user(user_id: int, user: User):
    if user_id in users:
        raise HTTPException(status_code=400, detail="User already exists")
    users[user_id] = user
    return {"message": "User created", "user": users[user_id]}

# -------------------------
# READ - GET
# -------------------------
@app.get("/users/")
def get_users():
    return users

@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    return users[user_id]

# -------------------------
# UPDATE (FULL) - PUT
# -------------------------
@app.put("/users/{user_id}")
def update_user(user_id: int, user: User):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    users[user_id] = user
    return {"message": "User fully updated", "user": users[user_id]}

# -------------------------
# UPDATE (PARTIAL) - PATCH
# -------------------------
@app.patch("/users/{user_id}")
def partial_update_user(user_id: int, user: UserUpdate):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")

    stored_user = users[user_id]

    if user.name is not None:
        stored_user.name = user.name
    if user.age is not None:
        stored_user.age = user.age

    return {"message": "User partially updated", "user": stored_user}

# -------------------------
# DELETE
# -------------------------
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    del users[user_id]
    return {"message": f"User {user_id} deleted"}
