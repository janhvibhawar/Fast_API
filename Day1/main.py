import mysql.connector
from pydantic import BaseModel
from fastapi import FastAPI  #FastAPI is class here

app = FastAPI()   # app is object of FastAPi here
class Student(BaseModel):
    name: str
    email: str
    course: str

# Default (root) endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI app!"}


# helper function for database connection 
def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="student_db"
    )
    return connection


# Health check endpoint
@app.get("/health")
def health_check():
    try:
        connection = get_db_connection()

        if connection.is_connected():
            connection.close()

        return{
            "status":"success",
            "message": "MySQL connected successfully"
        }

    except mysql.connector as error:
        return {
            "status" : "error",
            "message" : str(error)
        }

@app.post("/students", status_code=201)
def create_students(student: Student):

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO students (name, email, course)
        VALUES(%s, %s, %s)
    """
    
    values = (
        student.name,
        student.email,
        student.course
    )

    cursor.execute(query,values)

    connection.commit()

    student_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return {
        "messag" : "Student created successfully",
        "student_id" : student_id
    }