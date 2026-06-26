import db

def login():
    teacher_id = input("Enter Teacher ID: ")
    password = input("Enter Password: ")
    if db.check_teacher_login(teacher_id, password):
        print("Login successful!")
        return True
    else:
        print("Invalid ID or password.")
        return False

def menu():
    db.create_table()
    
    if not login():
        return
    
    while True:
        print("\n--- Student Database Menu ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Name: ")
            age = int(input("Age: "))
            department = input("Department: ")
            email = input("Email: ")
            phone = input("Phone: ")
            db.add_student(name, age, department, email, phone)
            print(" Student added successfully!")

        elif choice == "2":
            students = db.view_students()
            for s in students:
                print(s)

        elif choice == "3":
            student_id = int(input("Enter Student ID to update: "))
            name = input("New Name: ")
            age = int(input("New Age: "))
            department = input("New Department: ")
            email = input("New Email: ")
            phone = input("New Phone: ")
            db.update_student(student_id, name, age, department, email, phone)
            print("Student updated successfully!")

        elif choice == "4":
            student_id = int(input("Enter Student ID to delete: "))
            db.delete_student(student_id)
            print(" Student deleted successfully!")

        elif choice == "5":
            print("Exiting program...")
            break

        else:
            print(" Invalid choice, try again.")

if __name__ == "__main__":
    menu()
    