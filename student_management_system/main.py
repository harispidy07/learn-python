from student_operation import (
    add_student,
    view_student,
    update_student,
    delete_student
)


# Main Menu
def main():

    while True:

        print("\n================================")
        print("   STUDENT PROFILE SYSTEM")
        print("================================")

        print("1. Add Student")
        print("2. View Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            add_student()

        elif choice == "2":

            view_student()

        elif choice == "3":

            update_student()

        elif choice == "4":

            delete_student()

        elif choice == "5":

            print("Program closed.")
            break

        else:

            print("Invalid choice!")


# Start program
main()