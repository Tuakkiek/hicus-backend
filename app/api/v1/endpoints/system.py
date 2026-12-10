from fastapi import APIRouter

router = APIRouter(
    prefix="/system", 
    tags=["System"]
) 

@router.get("/health")
def health_check(): 
    return {
        "status": "health", 
        "service": "hicus-backend"
    }

@router.get("/infor")
def get_infor(): 
    return {
        "name": "Hicus", 
        "version": "0.1.0", 
        "description": "Omnichannel AI Commerce Platform"
    }

