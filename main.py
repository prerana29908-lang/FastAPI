from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from database import engine, get_db
import model
import schemas
from model import Student

app = FastAPI()

model.Base.metadata.create_all(bind=engine)

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/health")
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {
            "status": "ok",
            "database": "connected ✅"
        }
    except Exception as e:
        return {
            "status": "error",
            "database": str(e)
        }

# 👇 Paste this after the health_check() function

@app.post("/students")
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    new_student = Student(
        name=student.name,
        age=student.age
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        "message": "Student added successfully",
        "student": {
            "id": new_student.id,
            "name": new_student.name,
            "age": new_student.age
        }
    }