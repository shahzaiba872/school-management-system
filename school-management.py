# school_management.py

students = []

def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = input("Enter Student Age: ")
    marks = input("Enter Student Marks: ")

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "marks": marks
    }
    students.append(student)
    print("Student added successfully!\n")

def show_students():
    if not students:
        print("No students yet!\n")
        return

    print("\n--- Student List ---")
    for s in students:
        print(f"ID: {s['id']}, Name: {s['name']}, Age: {s['age']}, Marks: {s['marks']}")
    print("--------------------\n")

def search_student():
    search_id = input("Enter Student ID to search: ")
    for s in students:
        if s['id'] == search_id:
            print(f"Found Student → ID: {s['id']}, Name: {s['name']}, Age: {s['age']}, Marks: {s['marks']}\n")
            return
    print("Student not found!\n")

def delete_student():
    delete_id = input("Enter Student ID to delete: ")
    for i, s in enumerate(students):
        if s['id'] == delete_id:
            students.pop(i)
            print("Student deleted successfully!\n")
            return
    print("Student not found!\n")

def update_student():
    update_id = input("Enter Student ID to update: ")
    for s in students:
        if s['id'] == update_id:
            print("Leave blank to keep current value.")
            name = input(f"Enter new Name ({s['name']}): ")
            age = input(f"Enter new Age ({s['age']}): ")
            marks = input(f"Enter new Marks ({s['marks']}): ")

            if name.strip(): s['name'] = name
            if age.strip(): s['age'] = age
            if marks.strip(): s['marks'] = marks

            print("Student updated successfully!\n")
            return
    print("Student not found!\n")

def main():
    while True:
        print("===== School Management System =====")
        print("1. Add Student")
        print("2. Show Students")
        print("3. Search Student by ID")
        print("4. Delete Student by ID")
        print("5. Update Student by ID")
        print("6. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            show_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            update_student()
        elif choice == "6":
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Try again.\n")

if __name__ == "__main__":
    main()
