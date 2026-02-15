from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas import StudentCreate, StudentUpdate, StudentRead
from typing import List
import crud

router = APIRouter()



@router.post("/", response_model=StudentRead, status_code=201)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, student)

@router.get("/", response_model=List[StudentRead])
def get_students(db: Session = Depends(get_db)):
    return crud.get_students(db)

@router.get("/{student_id}", response_model=StudentRead)
def get_student_by_id(student_id : int, db : Session = Depends(get_db)):
    student = crud.get_student_by_id(db, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found!")
    return student

@router.put("/{student_id}", response_model=StudentRead)
def update_student(student_id: int, student_data: StudentUpdate, db: Session = Depends(get_db)):
    student = crud.update_student(db, student_id, student_data)
    if not student:
        raise HTTPException(status_code=404, detail= "Student not found!")
    return student

@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    success = crud.delete_student(db, student_id)

    if not success:
        raise HTTPException(status_code=404, detail="Student not found!")
    return {"message": "Student deleted successfully!"}