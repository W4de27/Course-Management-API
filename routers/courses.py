from fastapi import APIRouter, Depends, HTTPException
from schemas import CourseCreate, CourseRead, CourseUpdate
from sqlalchemy.orm import Session
from database import get_db
from typing import List
import crud


router = APIRouter()


@router.post("/", response_model=CourseRead, status_code=201)
def create_course(course : CourseCreate, db: Session = Depends(get_db)):
    return crud.create_course(db, course)

@router.get("/", response_model=List[CourseRead])
def get_courses(db : Session = Depends(get_db)):
    return crud.get_courses(db)

@router.get("/{course_id}", response_model=CourseRead)
def get_course_by_id(course_id: int, db : Session = Depends(get_db)):
    course = crud.get_course_by_id(db, course_id)
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found!")
    return course

@router.put("/{course_id}", response_model=CourseRead)
def update_course(course_id: int, course_data: CourseUpdate, db: Session = Depends(get_db)):
    course = crud.update_course(db, course_id, course_data)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found!")
    return course

@router.delete("/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db)):
    success = crud.delete_course(db, course_id)
    if not success:
        raise HTTPException(status_code=404, detail="Course not found!")
    return {"message": "Course deleted successfully!"}