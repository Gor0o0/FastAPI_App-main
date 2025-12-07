import uvicorn
from fastapi import FastAPI
from app.handlers import router  

def get_app() -> FastAPI:
    application = FastAPI()
    application.include_router(router)
    return application

app = get_app()

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
