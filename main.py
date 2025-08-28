from fastapi import FastAPI, HTTPException,APIRouter
import uvicorn
from pydantic import BaseModel
from src.api.endpoints.hello_world import router as router_hello
from src.api.endpoints.config_show import router as router_config
app = FastAPI()

app.include_router(router_hello)
app.include_router(router_config)

if __name__ == '__main__':
    uvicorn.run('main:app',reload=True)