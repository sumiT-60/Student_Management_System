class Student:
    def __init__(self, student_id, name, age, course, marks):
        self.__student_id = student_id
        self.__name = name
        self.__age = age
        self.__course = course
        self.__marks = marks

    # ---------- Getter Methods ----------

    def get_student_id(self):
        return self.__student_id

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def get_course(self):
        return self.__course

    def get_marks(self):
        return self.__marks

    # ---------- Setter Methods ----------

    def set_name(self, name):
        self.__name = name

    def set_age(self, age):
        self.__age = age

    def set_course(self, course):
        self.__course = course

    def set_marks(self, marks):
        self.__marks = marks

    # ---------- Convert Object into Dictionary ----------

    def to_dict(self):
        return {
            "student_id": self.__student_id,
            "name": self.__name,
            "age": self.__age,
            "course": self.__course,
            "marks": self.__marks
        }

    # ---------- Create Object from Dictionary ----------

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["student_id"],
            data["name"],
            data["age"],
            data["course"],
            data["marks"]
        )

    # ---------- Display Student ----------

    def __str__(self):
        return (
            f"\nStudent ID : {self.__student_id}"
            f"\nName       : {self.__name}"
            f"\nAge        : {self.__age}"
            f"\nCourse     : {self.__course}"
            f"\nMarks      : {self.__marks}"
        )