from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.api.v1.router import api_router
from app.core.config import get_settings 

settings = get_settings()

app = FastAPI(
    title = f"{settings.app_name} API", 
    description = settings.app_description, 
    version = settings.app_version, 
    debug = (
        settings.app_debug 
        and settings.app_env == "development"
    )
)

app.include_router(
    api_router, 
    prefix=settings.api_v1_prefix
)
@app.get("/")
def root(): 
    return {
        "name": "hicus", 
        "version": "0.1.0", 
        "description": "Omnichannel AI Commerce Platform", 
        "slogan": "It all start with Hi."
    }