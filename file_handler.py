# file_handler.py

import json
from student import Student


class FileHandler:

    @staticmethod
    def save_students(filename, students):
        """
        Save all students into JSON file.
        """

        data = []

        for student in students.values():
            data.append(student.to_dict())

        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

    @staticmethod
    def load_students(filename):
        """
        Load students from JSON file.
        """

        students = {}

        try:
            with open(filename, "r") as file:
                data = json.load(file)

                for student_data in data:
                    student = Student.from_dict(student_data)
                    students[student.get_student_id()] = student

        except FileNotFoundError:
            pass

        except json.JSONDecodeError:
            pass

        return students