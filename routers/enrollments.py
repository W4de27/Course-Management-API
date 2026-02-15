from fastapi import APIRouter, Depends, HTTPException
from database import get_db
from schemas import EnrollmentCreate, EnrollmentRead
from sqlalchemy.orm import Session
from typing import List
import crud


router = APIRouter()


@router.post("/", response_model=EnrollmentRead, status_code=201)
def create_enrollment(enrollment: EnrollmentCreate, db: Session = Depends(get_db)):
    new_enrollment = crud.create_enrollment(db, enrollment)
    if not new_enrollment:
        raise HTTPException(status_code=400, detail="Invalid enrollment or duplicate enrollment!")
    return new_enrollment

@router.get("/", response_model=List[EnrollmentRead])
def get_enrollments(db: Session = Depends(get_db)):
    return crud.get_enrollments(db)

@router.get("/{enrollment_id}", response_model=EnrollmentRead)
def get_enrollment_by_id(enrollment_id: int, db: Session = Depends(get_db)):
    enrollment = crud.get_enrollment_by_id(db, enrollment_id)
    if not enrollment:
        raise HTTPException(status_code=404, detail="Enrollment not found!")
    return enrollment

@router.delete("/{enrollment_id}")
def delete_enrollment(enrollment_id: int, db: Session = Depends(get_db)):
    success = crud.delete_enrollment(db, enrollment_id)

    if not success:
        raise HTTPException(status_code=404, detail="Enrollment not found!")
    return {"message": "Enrollment deleted successfully!"}