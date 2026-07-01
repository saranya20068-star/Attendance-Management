from db import cursor

query = """
SELECT s.roll_no,
       s.name,
       a.attendance_date,
       a.status
FROM students s
JOIN attendance a
ON s.id = a.student_id
"""

cursor.execute(query)

records = cursor.fetchall()

for record in records:
    print(record)