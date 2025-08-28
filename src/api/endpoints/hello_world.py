from fastapi import APIRouter

router = APIRouter(prefix='/home')

@router.get('/')
async def hello():
    return {'result':'Hello world!'}