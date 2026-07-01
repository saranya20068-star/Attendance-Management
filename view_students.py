from db import cursor

cursor.execute("SELECT * FROM students")

students = cursor.fetchall()

for student in students:
    print(student)