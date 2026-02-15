from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from decimal import Decimal

# ---------------------------- Student Schemas -----------------------------
class StudentCreate(BaseModel):
    name : str
    email : str
    age : int

class StudentRead(BaseModel):
    id : int
    name : str
    email : str
    age : int
    created_at : datetime
    class Config():
        from_attributes = True

class StudentUpdate(BaseModel):
    name : Optional[str] = None
    email : Optional[str] = None
    age : Optional[int] = None


# ---------------------------- Course Schemas -----------------------------
class CourseCreate(BaseModel):
    title : str
    description : str
    price : Decimal
    is_active : bool

class CourseRead(BaseModel):
    id : int
    title : str
    description : str
    price : Decimal
    is_active : bool = True
    created_at : datetime
    class Config():
        from_attributes = True

class CourseUpdate(BaseModel):
    title : Optional[str] = None
    description : Optional[str] = None
    price : Optional[Decimal] = None
    is_active : Optional[bool] = None


# ---------------------------- Enrollment Schemas -----------------------------
class EnrollmentCreate(BaseModel):
    student_id : int
    course_id : int

class EnrollmentRead(BaseModel):
    id : int
    student_id : int
    course_id : int
    enrolled_at : datetime
    class Config():
        from_attributes = True



# -------------------------  Neested Schemas ------------------------
class StudentMini(BaseModel):
    id: int
    name: str
    class Config:
        from_attributes = True

class CourseMini(BaseModel):
    id: int
    title: str
    class Config:
        from_attributes = True

class EnrollmentsRead(BaseModel):
    id: int
    student: StudentMini
    course : CourseMini
    class Config:
        from_attributes = True