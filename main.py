from fastapi import FastAPI
from routers import students, courses, enrollments
from models import Base
from database import engine

app = FastAPI(
    title="Student Course Management API",
    description="API for managing students, courses, and enrollments",
    version="1.0.0"
)

Base.metadata.create_all(bind= engine)

app.include_router(students.router, prefix="/students", tags=["Students"])
app.include_router(courses.router, prefix="/courses", tags=["Courses"])
app.include_router(enrollments.router, prefix="/enrollments", tags=["Enrollments"])