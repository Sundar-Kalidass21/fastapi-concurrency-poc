# FastAPI Concurrency Playground (Python 3.12)

This project demonstrates how FastAPI handles concurrency using synchronous and asynchronous endpoints, multithreading, and multiprocessing.  
It is intended for learning, interviews, and technical blogging.

---

## Tech Stack
- Python 3.12
- FastAPI
- Uvicorn

---

## Project Structure

fastapi-concurrency-playground/
│
├── app/
│   ├── main.py
│   ├── api/
│   │   ├── sync_api.py
│   │   ├── async_api.py
│   │   ├── thread_api.py
│   │   └── process_api.py
│   └── core/
│       ├── cpu_tasks.py
│       └── io_tasks.py
│
├── requirements.txt
└── README.md

---

## Installation & Run

pip install -r requirements.txt  
uvicorn app.main:app --workers 4

Open Swagger UI:

http://127.0.0.1:8000/docs

---

## API Endpoints & Concepts

| Endpoint        | Type        | Concept Implemented                              |
|-----------------|-------------|--------------------------------------------------|
| /sync           | def         | Blocking execution using thread pool             |
| /async          | async def   | Non-blocking execution using event loop          |
| /async-io       | async def   | Concurrent I/O with asyncio.gather               |
| /thread-cpu     | def         | CPU-bound task with threads (GIL limited)        |
| /process-cpu    | def         | CPU-bound task with multiprocessing (parallel)   |

---

## Concept Summary

- Sync endpoints run in FastAPI’s thread pool and block a worker thread.
- Async endpoints run on a single-threaded event loop and are non-blocking.
- Threads share memory but are limited by Python’s GIL for CPU-bound tasks.
- Processes use separate memory and provide true parallelism.

---

## Golden Rule

Async is best for waiting.  
Threads are for blocking I/O.  
Processes are for computing.

---

## When to Use What

| Workload            | Recommended Approach |
|---------------------|----------------------|
| API / Network calls | Async                |
| Database queries    | Async                |
| Blocking libraries  | Sync                 |
| CPU-heavy tasks     | Multiprocessing      |

---

## Learning Outcome

By using this project, you will understand:
- FastAPI’s execution model
- Async vs sync behavior
- GIL limitations
- When to use threads or processes

---
