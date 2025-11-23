“Let’s build a small web service together.”

You’ll be working in the language of your choice.
Please run this locally as you code.

Your task:
Implement a simple REST API for managing “tasks” in a to-do system. Each task should have:

an integer id

a title (string)

a completed flag (boolean)

You should support the following endpoints:

Create a new task
POST /tasks
Body contains a title.
Return the created task with its assigned ID.

Get a task by ID
GET /tasks/{id}
Return 404 if it doesn't exist.

List all tasks
GET /tasks

Mark a task as completed
POST /tasks/{id}/complete
Return the updated task.

Your data can be stored in memory.

Concurrency Requirement

Add an endpoint:

POST /tasks/bulk-create

This endpoint receives a list of titles.
For each title, you should create a task in parallel, using either threads or async — whichever is idiomatic in your chosen language.

Each task creation should simulate a small delay (e.g., 100–300 ms) to mimic I/O latency.

Return the list of created tasks once all creations finish.

Notes

Please structure your code cleanly.

You should be able to run and test the server locally.

Feel free to look things up if needed.