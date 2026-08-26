import os
import json


# JSON file location
STUDENT_FOLDER = "students"
FILE_PATH = os.path.join(STUDENT_FOLDER, "students.json")


# Create students folder
os.makedirs(STUDENT_FOLDER, exist_ok=True)


# Create JSON file if it does not exist
if not os.path.exists(FILE_PATH):

    with open(FILE_PATH, "w") as file:
        json.dump([], file, indent=4)


# Read all students
def read_students():

    with open(FILE_PATH, "r") as file:
        students = json.load(file)

    return students


# Save all students
def save_students(students):

    with open(FILE_PATH, "w") as file:
        json.dump(students, file, indent=4)


# Check whether student exists
def student_exists(student_id):

    students = read_students()

    for student in students:

        if student["student_id"] == student_id:
            return True

    return False