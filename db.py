import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Saranya@2006",
    database="attendance_system"
)

cursor = conn.cursor()

print("Database Connected Successfully!")