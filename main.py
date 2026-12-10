from fastapi import FastAPI
import json



app = FastAPI()

@app.get('/')
def greet():
    return {"message":"hello welcome to course"}
@app.get('/about')
def about():
    return{"message":"This is about page"}

@app.get('/contact')
def contact():
    return {"message":"This is contact"}
@app.get('/hello')
def hello():
    return {"message":"Hello, World!"}

def get_data():
    with open("students.json" , "r") as file:
        return json.load(file)

@app.get('/student')
def student():
    return get_data()

