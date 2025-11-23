from fastapi import FastAPI, Path
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

#create a class for request body
#by using a base model, in our swaggerui, it tells us what to input
class Student(BaseModel):
    name : str
    age : int
    year: str

#create a class for updating
class UpdateStudent(BaseModel):
    name : Optional[str] = None
    age : Optional[int] = None
    year : Optional[str] = None


#creating endpoint notes
"""""
end point:
ex. amazon.com/create-user
This endpoint creates a create-user endpoint, 
and we will need to post some data to get to that user
"""
students = {
    1 : {
        "name": "john",
        "age": 17,
        "class" : "year 12"
    },
    2 : {
        "name": "linsay",
        "age": 18,
        "class" : "year 11"
    }
}

#first api
@app.get("/")
def index():
    return {"name": "First Data"}


#ERRRORRRR ----
# @app.get("/funsies/{student_id}")
# def get_student():
#     if student_id not in students:
#         return {}
#     return students[student_id]
#you need to define student_id in the funciton so it knows how to used it/what to convert to


#if we type in students/1 -- we want to get the student with id-1
#we want to take a parameter of {id}
#using input path (not query)
@app.get("/student/{student_id}")
def get_student(student_id : int = Path(..., description="The ID of the student you want to view")):
    if student_id not in students:
        return {}
    return students[student_id]

@app.get("/students")
def return_all_students():
    print("all students")
    return students

#using query parameter
#here we have two of the same methods
#we will take name as the query parameter
@app.get("/get-by-name")
def get_student(name : str, test : int):
    for id, item in students.items():
        if item["name"] == name:
            return item
    return {"Data": "Not found"}

#Making things optional
# @app.get("/get-by-name")
# def get_student(name : Optional[str] = None):
#     for id, item in students.items():
#         if item["name"] == name:
#             return item
#     return {"Data": "Not found"}

#combining path and query parameters
#http://127.0.0.1:8000/get-by-name?student_id=1&name=john&test=2 AND
#http://127.0.0.1:8000/get-by-name/1&name=john&test=2
#both work

@app.get("/get-by-name/{student_id}")
def get_student(*, student_id: int, name : str, test : int):
    for student_id in students:
        if students[student_id]["name"] == name:
            return students[student_id]
    return {"Data": "Not found"}

#request body and POST
#request body looks like:
# {
#     "name" : "jim", 
#     "age" : 20,
#.     "year" : "college"
# }

@app.post("/create-student/{student_id}")
def create_student(student_id: int, student: Student):
    if student_id in students:
        return {"Error": "Student exists already"}
    students[student_id] = student
    return students[student_id]

@app.put("/update-student/{student_id}")
def update_student(student_id: int, student: UpdateStudent):
    if student_id not in students:
        return {"Error" : "This student does not exists"}
    
    if student.name is not None:
        students[student_id]["name"] = student.name
    if student.age is not None:
        students[student_id]["age"] = student.age
    if student.year is not None:
        students[student_id]["class"] = student.year

    return students[student_id]

@app.delete("/delete-student/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        return {"Error": "student not found"}
    else:
        del students[student_id]
        return {"Message": f"{student_id} deleted successfully"}











