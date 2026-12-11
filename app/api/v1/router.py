from fastapi import APIRouter

from app.api.v1.endpoints import system
from app.api.v1.endpoints import messenger

api_router = APIRouter()

api_router.include_router(system.router)
api_router.include_router(messenger.router)