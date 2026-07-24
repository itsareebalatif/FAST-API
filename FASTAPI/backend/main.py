from fastapi import FastAPI
from fastapi import Body
from pydantic import BaseModel

app=FastAPI()

class post(BaseModel):
    title:str
    content:str




@app.get("/login")
def root():
    return{"message":"Welcome to the API"}

@app.get("/user")
def get_post():
    return {"data":"Hello Areeba"}


@app.post("/createpost")
def create_post(new_post: post):
    print(new_post.title)
    return {"message":f"Successfully printed {new_post} msg"}

