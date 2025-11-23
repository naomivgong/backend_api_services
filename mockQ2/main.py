#all our routes
from fastapi import FastAPI
from functions import User, UserManager
from pydantic import BaseModel

class UserList(BaseModel):
    #request bodies are not auto converted
    user_ids : list[int]

app = FastAPI()
user_manager = UserManager()


@app.post("/users/{user_id}/record")
def record_api_call(user_id : int):
    current_calls = user_manager.record_user_call(user_id)
    return current_calls

@app.get("/users/{user_id}")
def user_api_count(user_id : int):
    user_api_count = user_manager.user_count(user_id)
    return user_api_count

@app.post("/user/{user_id}/reset")
def reset_count(user_id : int):
    return user_manager.reset(user_id)

@app.post("/users/bulk-record")
def user_bulk_record(user_id_list : UserList):
    user_ids = user_id_list.user_ids
    updated_dict = user_manager.bulk_record(user_ids)
    return updated_dict
    

