from fastapi import APIRouter
from threading import Thread
from app.core.cpu_tasks import cpu_task

router = APIRouter()

@router.get("/thread-cpu")
def thread_cpu():
    result = []

    def worker():
        result.append(cpu_task())

    t = Thread(target=worker)
    t.start()
    t.join()

    return {"api": "/thread-cpu", "concept": "CPU task with threads (GIL limited)", "result": result[0]}