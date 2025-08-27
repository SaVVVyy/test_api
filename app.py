from fastapi import FastAPI
import uvicorn
import  webbrowser

from fastapi import FastAPI, Request, status
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import ResponseValidationError
from fastapi.responses import JSONResponse

app = FastAPI()

@app.exception_handler(ResponseValidationError)
async def validation_exception_handler(request: Request, exc: ResponseValidationError):
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=jsonable_encoder({"detail": exc.errors()}),
    )
    
@app.get('/cnt/{number}')
def hello(number:int):
    return f'Hello world: {number}'

if __name__ == '__main__':
        # Указываем путь к Chrome
    chrome_path = 'open -a /Applications/Google\ Chrome.app %s'
    webbrowser.get(chrome_path).open('http://127.0.0.1:8000')
    
    uvicorn.run(app)