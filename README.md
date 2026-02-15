# 🚀 Course Management API

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-009688?style=for-the-badge&logo=fastapi)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-red?style=for-the-badge&logo=sqlalchemy)
![MySQL](https://img.shields.io/badge/MySQL-Database-orange?style=for-the-badge&logo=mysql)
![Status](https://img.shields.io/badge/Status-Production--Ready-success?style=for-the-badge)

> A production-ready RESTful API built using FastAPI and MySQL to manage students, courses, and enrollments.  
> Designed with clean architecture, relational modeling, and modern backend best practices.

---

## 📌 Overview

The **Course Management API** simulates a real-world academic management system.

It provides structured CRUD operations for:

- 👨‍🎓 Students  
- 📚 Courses  
- 📝 Enrollments  

This project demonstrates backend engineering principles including ORM modeling, relational database design, and nested schema serialization.

---

## ⚙️ Tech Stack

| Technology | Purpose |
|------------|----------|
| FastAPI | High-performance API framework |
| SQLAlchemy 2.x | ORM & relational modeling |
| MySQL | Database system |
| Pydantic v2 | Data validation & serialization |
| Uvicorn | ASGI server |

---

## 🧠 Architecture Highlights

- ✅ Modular router-based structure  
- ✅ Separation of concerns (Models / Schemas / CRUD / Routers)  
- ✅ Typed SQLAlchemy 2.x ORM models  
- ✅ Nested relational responses  
- ✅ Clean, scalable project structure  
- ✅ Automatic Swagger documentation  

---

## 📂 Project Structure

```
Course_Management_API/
│── main.py
│── database.py
│── models.py
│── schemas.py
│── crud.py
│── routers/
│   ├── students.py
│   ├── courses.py
│   ├── enrollments.py
```

---

## 🗄 Database Relationships

- A **Student** can enroll in multiple Courses.
- A **Course** can have multiple Students.
- The **Enrollment** table manages the many-to-many relationship.

This structure reflects real-world relational database implementation using MySQL.

---

## 🚀 Features

### 👨‍🎓 Students
- Create student
- Retrieve all students
- Retrieve student by ID
- Update student
- Delete student

### 📚 Courses
- Create course
- Retrieve all courses
- Update course
- Delete course

### 📝 Enrollments
- Enroll student in a course
- View enrollments with nested student & course data

---

## ▶️ Run Locally

### 1️⃣ Clone Repository

```bash
git clone https://github.com/W4de27/Course-Management-API.git
```

### 2️⃣ Navigate Into Project

```bash
cd Course-Management-API
```

### 3️⃣ Create & Activate Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 5️⃣ Run Server

```bash
uvicorn main:app --reload
```

Open your browser:

```
http://127.0.0.1:8000/docs
```

Interactive Swagger documentation will be available.

---

## 📖 API Documentation

- Swagger UI → `/docs`
- ReDoc → `/redoc`

---

## 🎯 What This Project Demonstrates

- RESTful API development  
- SQLAlchemy ORM expertise  
- Relational database modeling  
- Data validation with Pydantic  
- Clean backend architecture  
- Real-world CRUD workflow  

---

## 🔥 Future Improvements

- JWT Authentication  
- Role-based access control  
- Pagination & filtering  
- Alembic migrations  
- Docker support  
- Cloud deployment  

---

## 👨‍💻 Author

**Wade**  
Backend Developer | Python Enthusiast 🚀  

---

⭐ If you found this project useful, consider giving it a star.
