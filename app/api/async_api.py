from fastapi import APIRouter
import asyncio

router = APIRouter()

@router.get("/async")
async def async_endpoint():
    await asyncio.sleep(3)
    return {"api": "/async", "concept": "Non-blocking async using event loop"}

async def io_task(n: int):
    await asyncio.sleep(2)
    return f"task {n} completed"

@router.get("/async-io")
async def async_io():
    results = await asyncio.gather(
        io_task(1),
        io_task(2),
        io_task(3)
    )
    return {"api": "/async-io", "concept": "Async I/O concurrency", "results": results}