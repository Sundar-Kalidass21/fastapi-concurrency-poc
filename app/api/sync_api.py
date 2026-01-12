from fastapi import APIRouter
import time

router = APIRouter()

@router.get("/sync")
def sync_endpoint():
    time.sleep(3)
    return {"api": "/sync", "concept": "Blocking sync executed in thread pool"}