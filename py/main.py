from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import mysql.connector

app = FastAPI(title="Student Management API")

# ---------------- Database Connection ----------------
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",   # <- replace with your MySQL password
        database="student_management"
    )

# ---------------- Models ----------------
class Student(BaseModel):
    first_name: str
    last_name: str
    email: str
    date_of_birth: str

class Course(BaseModel):
    course_name: str
    course_code: str

class Enrollment(BaseModel):
    student_id: int
    course_id: int
    enrollment_date: str

# ---------------- Root ----------------
@app.get("/")
def root():
    return {"message": "Welcome to the Student Management API"}

# ============================================================
# Students CRUD
# ============================================================

@app.post("/students/")
def create_student(student: Student):
    db = get_db()
    cursor = db.cursor()
    sql = "INSERT INTO students (first_name, last_name, email, date_of_birth) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (student.first_name, student.last_name, student.email, student.date_of_birth))
    db.commit()
    return {"id": cursor.lastrowid, **student.dict()}

@app.get("/students/")
def get_students():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students")
    return cursor.fetchall()

@app.get("/students/{student_id}")
def get_student(student_id: int):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students WHERE student_id=%s", (student_id,))
    student = cursor.fetchone()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("UPDATE students SET first_name=%s, last_name=%s, email=%s, date_of_birth=%s WHERE student_id=%s",
                   (student.first_name, student.last_name, student.email, student.date_of_birth, student_id))
    db.commit()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student updated successfully"}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM students WHERE student_id=%s", (student_id,))
    db.commit()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}

# ============================================================
# Courses CRUD
# ============================================================

@app.post("/courses/")
def create_course(course: Course):
    db = get_db()
    cursor = db.cursor()
    sql = "INSERT INTO courses (course_name, course_code) VALUES (%s, %s)"
    cursor.execute(sql, (course.course_name, course.course_code))
    db.commit()
    return {"id": cursor.lastrowid, **course.dict()}

@app.get("/courses/")
def get_courses():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM courses")
    return cursor.fetchall()

@app.get("/courses/{course_id}")
def get_course(course_id: int):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM courses WHERE course_id=%s", (course_id,))
    course = cursor.fetchone()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@app.put("/courses/{course_id}")
def update_course(course_id: int, course: Course):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("UPDATE courses SET course_name=%s, course_code=%s WHERE course_id=%s",
                   (course.course_name, course.course_code, course_id))
    db.commit()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"message": "Course updated successfully"}

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM courses WHERE course_id=%s", (course_id,))
    db.commit()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"message": "Course deleted successfully"}

# ============================================================
# Enrollments CRUD
# ============================================================

@app.post("/enrollments/")
def create_enrollment(enrollment: Enrollment):
    db = get_db()
    cursor = db.cursor()
    sql = "INSERT INTO enrollments (student_id, course_id, enrollment_date) VALUES (%s, %s, %s)"
    cursor.execute(sql, (enrollment.student_id, enrollment.course_id, enrollment.enrollment_date))
    db.commit()
    return {"id": cursor.lastrowid, **enrollment.dict()}

@app.get("/enrollments/")
def get_enrollments():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT e.enrollment_id, s.first_name, s.last_name, c.course_name, e.enrollment_date
        FROM enrollments e
        JOIN students s ON e.student_id = s.student_id
        JOIN courses c ON e.course_id = c.course_id
    """)
    return cursor.fetchall()

@app.get("/enrollments/{enrollment_id}")
def get_enrollment(enrollment_id: int):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT e.enrollment_id, s.first_name, s.last_name, c.course_name, e.enrollment_date
        FROM enrollments e
        JOIN students s ON e.student_id = s.student_id
        JOIN courses c ON e.course_id = c.course_id
        WHERE e.enrollment_id=%s
    """, (enrollment_id,))
    enrollment = cursor.fetchone()
    if not enrollment:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return enrollment

@app.put("/enrollments/{enrollment_id}")
def update_enrollment(enrollment_id: int, enrollment: Enrollment):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("UPDATE enrollments SET student_id=%s, course_id=%s, enrollment_date=%s WHERE enrollment_id=%s",
                   (enrollment.student_id, enrollment.course_id, enrollment.enrollment_date, enrollment_id))
    db.commit()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return {"message": "Enrollment updated successfully"}

@app.delete("/enrollments/{enrollment_id}")
def delete_enrollment(enrollment_id: int):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM enrollments WHERE enrollment_id=%s", (enrollment_id,))
    db.commit()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return {"message": "Enrollment deleted successfully"}
