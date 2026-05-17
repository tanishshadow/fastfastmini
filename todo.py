from fastapi import FastAPI,HTTPException
from fastapi.responses import RedirectResponse
import sys,string
from pydantic import BaseModel


app = FastAPI()
count = 1
db = {}

class Task(BaseModel) :
    title :str
    

class responseTask(BaseModel):
    title:str
    task:dict




@app.get("/")
def home():
    return {"Message":"working"}

@app.post("/todos")
async def CreateTask(t:Task):
    global count
    task = {"rank":count,"title":t.title,"status":False}
    db[count] = task
    count+=1
    return task

@app.get("/todo/{id}")
def showTasks(id:int):
    if id not in db:
        raise HTTPException(status_code=404,detail = "Task not found in the database!!")
    
    return db[id]

@app.put("/todos/{id}")
def updateTask(id:int):
    if id not in db:
        raise HTTPException(status_code=404,detail="Task ID not found")
    task = db[id]
    task["status"] = True
    return task


@app.delete("/todos/{id}")
def deleteTask(id:int):
    if id not in db:
        raise HTTPException(status_code=404,detail="Task ID not found!")
    else:
        if db[id].get("status")!=True:
            raise HTTPException(status_code=404,detail="You have not completed the task!")
        else:
            del db[id]
            return db
            