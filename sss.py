students = []
running = True

while running:
    print("Student Data Organizer")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")
    print()

    if choice == '1':
        student = {}
        student['ID'] = input("Enter Student ID: ")
        student['Name'] = input("Enter Name: ")
        student['Age'] = input("Enter Age: ")
        student['Grade'] = input("Enter Grade: ")
        student['DOB'] = input("Enter Date of Birth (YYYY-MM-DD): ")
        subjects = input("Enter Subjects (comma-separated): ")
        student['Subjects'] = [s.strip() for s in subjects.split(',')]
        students.append(student)
        print("Student added successfully!\n")

    elif choice == '2':
        print("--- Display All Students ---")
        if not students:
            print("No student records found.\n")
        else:
            for s in students:
                print(f"Student ID: {s['ID']} | Name: {s['Name']} | Age: {s['Age']} | Grade: {s['Grade']} | Subjects: {', '.join(s['Subjects'])}")
            print()

    elif choice == '3':
        print("Exiting program. Goodbye!")
        running = False

    else:
        print("Invalid choice. Try again.\n")