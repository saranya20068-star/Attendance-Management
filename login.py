from db import cursor

username = input("Enter Username: ")
password = input("Enter Password: ")

query = """
SELECT * FROM users
WHERE username=%s AND password=%s
"""

cursor.execute(query, (username, password))

user = cursor.fetchone()

if user:
    print("Login Successful")
else:
    print("Invalid Username or Password")