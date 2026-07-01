while True:
    print("\n===== STUDENT ATTENDANCE SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Mark Attendance")
    print("4. View Attendance Report")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        exec(open("add_student.py").read())

    elif choice == "2":
        exec(open("view_students.py").read())

    elif choice == "3":
        exec(open("attendance.py").read())

    elif choice == "4":
        exec(open("report.py").read())

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid Choice")