from fastapi import FastAPI
from pydantic import BaseModel
###
app=FastAPI()

user_db={
    1:{"name":"ajay","age":21},
    2:{"name":"Raghu","age":22},
    3:{"name":"pandit","age":32},
    4:{"name":"shyam","age":43}
}

class User(BaseModel):
    name:str
    age:int

@app.put("/user_db/update/{user_id}")
def user_update(user_id:int,user:User):
    if user_id in user_db:
        user_db[user_id]=user.dict()
        print(user_db)   
        return {"message":"User updated successfully","user":user_db[user_id]}
    else:
        return {"message":"User Not Found"}

@app.delete("/user_db/delete/{user_id}")
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        return {"message":"User deleted successfully"}
    else:
        return {"message":"User not found"}