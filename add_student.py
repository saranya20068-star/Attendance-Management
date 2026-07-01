from db import cursor, conn

roll_no = input("Enter Roll Number: ")
name = input("Enter Student Name: ")
department = input("Enter Department: ")

query = """
INSERT INTO students
(roll_no, name, department)
VALUES (%s, %s, %s)
"""

cursor.execute(query, (roll_no, name, department))
conn.commit()

print("Student Added Successfully!")