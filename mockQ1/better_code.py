from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import threading
import time

#Use this as a reference on how to write good code....
# ------------------------
# Request Models
# ------------------------

class Task(BaseModel):
    title: str

class TitleList(BaseModel):
    title_list: list[str]


# ------------------------
# Task Manager
# ------------------------

class TaskManager:
    def __init__(self):
        self.tasks = []             # stores all tasks
        self.next_id = 1            # next task ID
        self.lock = threading.Lock() # ensures thread-safe ID generation

    def create(self, title: str):
        # thread-safe ID increment
        with self.lock:
            task_id = self.next_id
            self.next_id += 1
        
        task = {
            "task_id": task_id,
            "title": title,
            "completed": False
        }

        # thread-safe append
        with self.lock:
            self.tasks.append(task)

        return task

    def get(self, task_id: int):
        for task in self.tasks:
            if task["task_id"] == task_id:
                return task
        return None

    def list_all(self):
        return self.tasks

    def complete(self, task_id: int):
        task = self.get(task_id)
        if task:
            task["completed"] = True
        return task



# ------------------------
# FastAPI App + Manager
# ------------------------

app = FastAPI()
task_manager = TaskManager()


# ------------------------
# Endpoints
# ------------------------

@app.post("/task")
async def create_task(task: Task):
    created = task_manager.create(task.title)
    return created


@app.get("/task/{id}")
async def get_task(id: int):
    task = task_manager.get(id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.get("/tasks")
async def get_all_tasks():
    return task_manager.list_all()


@app.put("/tasks/{id}/complete")
async def mark_as_complete(id: int):
    task = task_manager.complete(id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.post("/tasks/bulk-create")
async def bulk_create(titles: TitleList):
    titles_list = titles.title_list
    threads = []
    created_tasks = []

    def worker(title):
        time.sleep(0.1)                  # simulate IO delay
        new_task = task_manager.create(title)
        created_tasks.append(new_task)

    for title in titles_list:
        t = threading.Thread(target=worker, args=(title,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    return created_tasks
