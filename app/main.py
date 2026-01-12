from fastapi import FastAPI
from app.api.sync_api import router as sync_router
from app.api.async_api import router as async_router
from app.api.thread_api import router as thread_router
from app.api.process_api import router as process_router

app = FastAPI(title="FastAPI Concurrency Demo")

app.include_router(sync_router)
app.include_router(async_router)
app.include_router(thread_router)
app.include_router(process_router)