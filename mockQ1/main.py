from fastapi import FastAPI, HTTPException
from  pydantic import BaseModel
import threading
import time

class Task(BaseModel):
    title : str

class TitleList(BaseModel):
    title_list : list

app = FastAPI()
global_task_id  = 1

tasks = []

# {
#     task_id : {
#         "task_title" : title, 
#         "completed_flag" : flag
#     }
# }


@app.post("/task")
async def create_task(task: Task):
    global global_task_id
    task_id = global_task_id
    global_task_id += 1
    completed_flag = False
    task_title = task.title
    task = { 
            "task_id" : task_id,
            "title" : task_title, 
            "completed" : completed_flag
            }
    tasks.append(task)
    return {"task id": task_id }

@app.get("/task/{id}")
async def get_id(id : int):
    for task in tasks:
        task_id = task["task_id"]
        if task_id == id:
            return task
    raise HTTPException(status_code=404, detail=f"task {id} not found")


@app.get("/tasks")
async def get_all_tasks():
    return tasks

@app.put("/tasks/{id}/complete")
async def mark_as_complete(id : int):
    for task in tasks:
        task_id = task["task_id"]
        if task_id == id:
            task["completed"] = True
            return task
    raise HTTPException(status_code = 404, detail="task does not exist")

def create_task_internal(title : str):
    global global_task_id
    task_id = global_task_id
    global_task_id += 1
    completed_flag = False
    task = { 
            "task_id" : task_id,
            "title" : title, 
            "completed" : completed_flag
            }
    tasks.append(task)
    return task



@app.post("/tasks/bulk-create")
async def bulk_create(titles : TitleList):
    list_of_titles = titles.title_list
    threads = []
    tasks_created = []

    def helper(title):
        time.sleep(0.1)
        task = create_task_internal(title)
        tasks_created.append(task)

    for title in list_of_titles:
        #target = helper,helper is the function that we want to call to do in parallel
        #each thread will execute helper. 
        title_thread = threading.Thread(target=helper, args=(title,))
        threads.append(title_thread)
        title_thread.start()
        time.sleep(0.1)

    ##In essence, thread.join() ensures that a specific thread
    #  finishes its work before the program's flow of execution
    #  continues in the calling thread.
    ##
    for thread in threads:
        thread.join()

    return tasks_created
