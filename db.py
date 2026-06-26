import sqlite3

DB_NAME = "students.db"

def connect():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        student_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        department TEXT,
        email TEXT UNIQUE,
        phone_number TEXT
    );
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS teachers (
        teacher_id INTEGER PRIMARY KEY,
        password TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()
    
def add_student(name, age, department, email, phone_number):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO students (name, age, department, email, phone_number)
    VALUES (?, ?, ?, ?, ?)
    """, (name, age, department, email, phone_number))
    conn.commit()
    conn.close()

def view_students():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    conn.close()
    return rows

def update_student(student_id, name, age, department, email, phone_number):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    UPDATE students
    SET name=?, age=?, department=?, email=?, phone_number=?
    WHERE student_id=?
    """, (name, age, department, email, phone_number, student_id))
    conn.commit()
    conn.close()

def delete_student(student_id):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE student_id=?", (student_id,))
    conn.commit()
    conn.close()
    
def check_teacher_login(teacher_id, password):
    conn = connect()
    cursor = conn.cursor()
    check = "SELECT * FROM teachers WHERE teacher_id=? AND password=?"
    cursor.execute(check, (teacher_id, password))
    result = cursor.fetchone()
    conn.close()
    return result is not None

