from fastapi import APIRouter
from multiprocessing import Process, Queue
from app.core.cpu_tasks import cpu_task

router = APIRouter()

@router.get("/process-cpu")
def process_cpu():
    q = Queue()

    def worker(queue):
        queue.put(cpu_task())

    p = Process(target=worker, args=(q,))
    p.start()
    p.join()

    return {"api": "/process-cpu", "concept": "CPU task with multiprocessing", "result": q.get()}