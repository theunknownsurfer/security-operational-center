import threading
import uvicorn
from fastapi import FastAPI

from app.api.routes import router
from app.services.scheduler import start_scheduler
from app.config import settings

app = FastAPI(title=settings.app_name)

app.include_router(router)


def background_jobs():
    start_scheduler()


def start():
    thread = threading.Thread(target=background_jobs, daemon=True)
    thread.start()
    uvicorn.run(app, host="127.0.0.1", port=8000)