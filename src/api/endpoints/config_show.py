from fastapi import FastAPI, APIRouter, HTTPException
from src.api.core.config import settings


router = APIRouter(prefix='/config')

@router.get('/')
async def show_config():
    if not settings.DEBUG:
        raise HTTPException(status_code=404,detail='Not found')
    return {
        "project_name": settings.PROJECT_NAME,
        "debug": settings.DEBUG,
        "api_prefix": settings.ALGORITHM,
        "postgres_url": str(settings.DATABASE_URL),
        "redis_url": str(settings.REDIS_URL) if settings.REDIS_URL else None
    }