
from sqlalchemy.orm import Session
from schemas import StudentCreate, StudentUpdate, CourseCreate, CourseUpdate, EnrollmentCreate
from models import Student, Course, Enrollment


# ------------------------- Student CRUD -----------------------
def create_student(db : Session, student: StudentCreate):
    new_student = Student(
        name = student.name,
        email = student.email,
        age = student.age
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student

def get_students(db : Session):
    return db.query(Student).all()

def get_student_by_id(db: Session, student_id: int):
    return db.query(Student).filter(Student.id == student_id).first()

def update_student(db: Session, student_id: int, student_data: StudentUpdate):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        return None

    if student_data.name is not None:
        student.name = student_data.name
    if student_data.email is not None:
        student.email = student_data.email
    if student_data.age is not None:
        student.age = student_data.age
    
    db.commit()
    db.refresh(student)

    return student

def delete_student(db: Session, student_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        return None
    db.delete(student)
    db.commit()

    return True


# ------------------------- Course CRUD -----------------------
def create_course(db: Session, course: CourseCreate):
    new_course = Course(
        title = course.title,
        description = course.description,
        price = course.price,
        is_active = True
    )
    db.add(new_course)
    db.commit()
    db.refresh(new_course)

    return new_course

def get_courses(db: Session):
    return db.query(Course).all()

def get_course_by_id(db: Session, course_id: int):
    return db.query(Course).filter(Course.id == course_id).first()

def update_course(db: Session, course_id: int, course_data: CourseUpdate):
    course = db.query(Course).filter(Course.id == course_id).first()

    if not course:
        return None
    
    if course_data.title is not None:
        course.title = course_data.title
    if course_data.description is not None:
        course.description = course_data.description
    if course_data.price is not None:
        course.price = course_data.price
    if course_data.is_active is not None:
        course.is_active = course_data.is_active
    
    db.commit()
    db.refresh(course)

    return course

def delete_course(db: Session, course_id: int):
    course = db.query(Course).filter(Course.id == course_id).first()

    if not course:
        return None
    
    db.delete(course)
    db.commit()

    return True


# ------------------------- Enrollment CRUD -----------------------
def create_enrollment(db: Session, enrollment: EnrollmentCreate):
    student = db.query(Student).filter(Student.id == enrollment.student_id).first()
    course = db.query(Course).filter(Course.id == enrollment.course_id).first()

    if not student:
        return None
    if not course:
        return None
    if not course.is_active:
        return None
    existing_enrollment = db.query(Enrollment).filter(Enrollment.student_id == enrollment.student_id, Enrollment.course_id == enrollment.course_id).first()
    if existing_enrollment:
        return None
        
    new_enrollment = Enrollment(
        student_id = enrollment.student_id,
        course_id = enrollment.course_id
    )
    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return new_enrollment

def get_enrollments(db: Session):
    return db.query(Enrollment).all()

def get_enrollment_by_id(db: Session, enrollment_id: int):
    return db.query(Enrollment).filter(Enrollment.id == enrollment_id).first()

def delete_enrollment(db: Session, enrollment_id: int):
    enrollment = db.query(Enrollment).filter(Enrollment.id == enrollment_id).first()

    if not enrollment:
        return None
    
    db.delete(enrollment)
    db.commit()

    return True