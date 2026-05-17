from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,HttpUrl
import string,random    
from fastapi.responses import RedirectResponse


app = FastAPI()
db = {}
clicks = {}
class ShortRequest(BaseModel):
    url : HttpUrl 
    
    
    
class ShortResponse(BaseModel):
    short_url :str
    code:str


@app.get("/")
def home()->dict:
    return {"Message":"Homepage"}

@app.post("/shorten")
async def shorten(request:ShortRequest):
    code = ''.join(random.choices(string.ascii_letters, k=6))
    db[code] = str(request.url)
    
    return ShortResponse(short_url=f"http://localhost:8000/{code}",code=code)


@app.get("/stats/{code}")

def stats(code:str):
    if code not in db:
        raise HTTPException(status_code=404,detail="Code not in the database")
    
    return {"code":code,"original_url":db[code],"clicks":clicks.get(code,0)}

@app.get("/{code}")
def redirect(code:str):
    url = db.get(code)
    if not url:
        raise HTTPException(status_code=404)
    clicks[code]=clicks.get(code,0)+1
    
    return RedirectResponse(url)
        
    

    
