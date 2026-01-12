import asyncio

async def io_task():
    await asyncio.sleep(2)
    return "I/O completed"