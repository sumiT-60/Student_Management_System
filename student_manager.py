# student_manager.py

from student import Student
from file_handler import FileHandler
from exceptions import (
    DuplicateStudentError,
    StudentNotFoundError,
    InvalidAgeError,
    InvalidMarksError
)


class StudentManager:

    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = FileHandler.load_students(filename)

    # -----------------------------
    # Save Data
    # -----------------------------
    def save_data(self):
        FileHandler.save_students(self.filename, self.students)

    # -----------------------------
    # Add Student
    # -----------------------------
    def add_student(self):

        try:

            student_id = int(input("Enter Student ID : "))

            if student_id in self.students:
                raise DuplicateStudentError(
                    "Student ID already exists."
                )

            name = input("Enter Name : ").strip()

            age = int(input("Enter Age : "))

            if age <= 0:
                raise InvalidAgeError(
                    "Age must be greater than 0."
                )

            course = input("Enter Course : ").strip()

            marks = float(input("Enter Marks : "))

            if marks < 0 or marks > 100:
                raise InvalidMarksError(
                    "Marks must be between 0 and 100."
                )

            student = Student(
                student_id,
                name,
                age,
                course,
                marks
            )

            self.students[student_id] = student

            self.save_data()

            print("\nStudent Added Successfully.")

        except ValueError:
            print("Invalid Input. Please enter correct values.")

        except DuplicateStudentError as e:
            print(e)

        except InvalidAgeError as e:
            print(e)

        except InvalidMarksError as e:
            print(e)

        except Exception as e:
            print("Unexpected Error :", e)

    # -----------------------------
    # View All Students
    # -----------------------------
    def view_students(self):

        if not self.students:
            print("\nNo student records found.")
            return

        print("\n========== Student Records ==========")

        for student in self.students.values():
            print(student)
            print("-" * 35)

    # -----------------------------
    # Search Student
    # -----------------------------
    def search_student(self):

        try:

            student_id = int(input("Enter Student ID : "))

            if student_id not in self.students:
                raise StudentNotFoundError(
                    "Student not found."
                )

            print("\nStudent Found")
            print(self.students[student_id])

        except ValueError:
            print("Invalid ID.")

        except StudentNotFoundError as e:
            print(e)

    # -----------------------------
    # Update Student
    # -----------------------------
    def update_student(self):

        try:

            student_id = int(input("Enter Student ID : "))

            if student_id not in self.students:
                raise StudentNotFoundError(
                    "Student not found."
                )

            student = self.students[student_id]

            print("\nLeave field empty to keep old value.\n")

            name = input(
                f"Name ({student.get_name()}): "
            ).strip()

            age = input(
                f"Age ({student.get_age()}): "
            ).strip()

            course = input(
                f"Course ({student.get_course()}): "
            ).strip()

            marks = input(
                f"Marks ({student.get_marks()}): "
            ).strip()

            if name:
                student.set_name(name)

            if age:
                age = int(age)

                if age <= 0:
                    raise InvalidAgeError(
                        "Age must be greater than 0."
                    )

                student.set_age(age)

            if course:
                student.set_course(course)

            if marks:
                marks = float(marks)

                if marks < 0 or marks > 100:
                    raise InvalidMarksError(
                        "Marks must be between 0 and 100."
                    )

                student.set_marks(marks)

            self.save_data()

            print("\nStudent Updated Successfully.")

        except ValueError:
            print("Invalid Input.")

        except StudentNotFoundError as e:
            print(e)

        except InvalidAgeError as e:
            print(e)

        except InvalidMarksError as e:
            print(e)

    # -----------------------------
    # Delete Student
    # -----------------------------
    def delete_student(self):

        try:

            student_id = int(input("Enter Student ID : "))

            if student_id not in self.students:
                raise StudentNotFoundError(
                    "Student not found."
                )

            del self.students[student_id]

            self.save_data()

            print("\nStudent Deleted Successfully.")

        except ValueError:
            print("Invalid ID.")

        except StudentNotFoundError as e:
            print(e)

    # -----------------------------
    # Filter Students by Course
    # -----------------------------
    def filter_students(self):

        course = input("Enter Course Name : ").strip().lower()

        found = False

        print("\n========== Filtered Students ==========")

        for student in self.students.values():

            if student.get_course().lower() == course:
                print(student)
                print("-" * 35)
                found = True

        if not found:
            print("No student found in this course.")

    # -----------------------------
    # Total Students
    # -----------------------------
    def total_students(self):

        return len(self.students)