from db import cursor, conn
from datetime import date

student_id = int(input("Enter Student ID: "))
status = input("Enter Status (Present/Absent): ")

query = """
INSERT INTO attendance
(student_id, attendance_date, status)
VALUES (%s, %s, %s)
"""

cursor.execute(
    query,
    (student_id, date.today(), status)
)

conn.commit()

print("Attendance Marked Successfully!")