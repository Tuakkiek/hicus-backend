from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.api.v1.router import api_router

app = FastAPI(
    title="Hicus API", 
    description="Omnichannel AI Commerce Platform", 
    version="0.1.0"
)

app.include_router(
    api_router, 
    prefix="/api/v1"
)
@app.get("/")
def root(): 
    return {
        "name": "hicus", 
        "version": "0.1.0", 
        "description": "Omnichannel AI Commerce Platform", 
        "slogan": "It all start with Hi."
    }