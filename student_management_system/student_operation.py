from file_operation import (
    read_students,
    save_students,
    student_exists
)


# Add Student
def add_student():

    print("\n===== ADD STUDENT =====")

    student_id = int(input("Enter Student ID: "))

    if student_exists(student_id):

        print("Student already exists!")
        return

    name = str(input("Enter Name: "))
    age = int(input("Enter Age: "))
    course = str(input("Enter Course: "))
    college = str(input("Enter College: "))

    student = {

        "student_id": student_id,
        "name": name,
        "age": age,
        "course": course,
        "college": college

    }

    students = read_students()

    students.append(student)

    save_students(students)

    print("Student added successfully!")


# View Student
def view_student():

    print("\n===== VIEW STUDENT =====")

    student_id = int(input("Enter Student ID: "))

    students = read_students()

    for student in students:

        if student["student_id"] == student_id:

            print("\nStudent Profile")
            print("-----------------------")
            print("Student ID :", student["student_id"])
            print("Name       :", student["name"])
            print("Age        :", student["age"])
            print("Course     :", student["course"])
            print("College    :", student["college"])

            return

    print("Student not found!")


# Update Student
def update_student():

    print("\n===== UPDATE STUDENT =====")

    student_id = int(input("Enter Student ID: "))

    students = read_students()

    for student in students:

        if student["student_id"] == student_id:

            student["name"] = input("Enter Name: ")
            student["age"] = input("Enter Age: ")
            student["course"] = input("Enter Course: ")
            student["college"] = input("Enter College: ")

            save_students(students)

            print("Student updated successfully!")

            return

    print("Student not found!")


# Delete Student
def delete_student():

    print("\n===== DELETE STUDENT =====")

    student_id = int(input("Enter Student ID: "))

    students = read_students()

    for student in students:

        if student["student_id"] == student_id:

            students.remove(student)

            save_students(students)

            print("Student deleted successfully!")

            return

    print("Student not found!")