from sqlite3
from sqlite3 import*

connection = sqlite3.connection("skibidi.db")
cursor = connection.cursor()
cursor.execute("""CREATE TABLE IF MOT EXISTS studens (
    id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, age INTEGER, major TEXT)""")

cursor.execute("""CREATE TABLE IF NOT EXISTS courses(course_id INTEGET PRIMARY KEY AUTOINCREMENT, course_name TEXT NOT NULL, instruction TEXT""")
cursor.execute("""CREATE TABLE IF NOT EXISTS courses(course_id INTEGER PRIMARY KEY AUTOINCREMENT, course_name TEXT NOT NULL, instruction TEXT""")
cursor.execute("""CREATE TABLE IF NOT EXISTS student_courses(student_id INTEGER, course_id INTEGER, FOREIGH KEY(student_id), REFERENCES(student(id), FOREIGH KEY(course_id) REFERENCES courses(course_id))""")
connection.commit()

def add_student():
    name = input("Введи своє ім'я: ")
    age = int(input("Введи свій вік"))
    major = input("Введи свою спеціальність")
    cursor.execute("""INSERT INTO students(name, age, major) VALUES(?,?,?)""", (name, age, major))
    connection.commit()
    print("Студента додано")
def add_course():
    course_name = input("Введіть назву курса")
    instructor = input("Введіть ім'я інструктора")
    cursor.execute("""INSERT INTO courses(course_name, instruction) VALUES(?,?)""", (course_name, instructor)
    connection.commit()
    print("Курс додано")

def show_courses():
        cursor.execute("""SELECT *  FROM courses""")
        courses = cursor.fetchall()
        for i in courses:
            print(i)
def update_student():
    student_id = int(input("введыть айди студента"))
    new_name = input("Введіть нове ім'я")
    new_age = int(input("Введіть новий вік"))
    new_major = input("Введіть нову спеціальність")
    cursor.execute("""UPDATE students SET name = ?, age = ? WHERE id = ?""", (new_name, new_age, student_id))
    connection.commit()
    print("Дані оновленно")

def enroll_course():
    student_id  = int(input("Введіть айді студента"))
    course_id = int(input)
    cursor.execute("""INSERT INTO student_courses(student_id, course_id) VALUES(?,?)""", (student_id, course_id))
    connection.commit()
    print("Студент записан на курс")