# 🎓 Student Management System

A Python-based **Student Management System** developed using **Object-Oriented Programming (OOP)** and **File Handling**. This application allows users to manage student records through a simple menu-driven interface.

---

# 📌 Features

* Add Student
* View All Students
* Update Student Details
* Delete Student
* Search Student by ID
* Filter Students by Course
* Store Data in JSON File
* Load Data Automatically on Startup
* Exception Handling
* Modular Code Structure

---

# 🛠 Technologies Used

* Python 3
* Object-Oriented Programming (OOP)
* JSON File Handling
* Exception Handling

---

# 📂 Project Structure

```text
Student_Management_System/
│
├── main.py
├── student.py
├── student_manager.py
├── file_handler.py
├── exceptions.py
├── students.json
├── README.md
└── Project_Report.pdf
```

---

# 📚 OOP Concepts Used

* Classes
* Objects
* Constructor (`__init__`)
* Encapsulation (Private Attributes)
* Getter and Setter Methods
* Class Methods
* Magic Method (`__str__`)
* Modular Programming

---

# ⚙️ Functionalities

### 1. Add Student

* Add a new student record.
* Prevent duplicate Student IDs.
* Validate age and marks.

### 2. View Students

* Display all student records.

### 3. Search Student

* Search a student using Student ID.

### 4. Update Student

* Modify existing student details.

### 5. Delete Student

* Remove a student record.

### 6. Filter Students

* Display students enrolled in a specific course.

### 7. File Handling

* Save student records into `students.json`.
* Load records automatically when the program starts.

### 8. Exception Handling

* Duplicate Student ID
* Invalid Age
* Invalid Marks
* Student Not Found
* Invalid User Input

---

# 💾 Data Storage

Student data is stored in a JSON file.

Example:

```json
[
    {
        "student_id": 101,
        "name": "Rahul",
        "age": 20,
        "course": "Python",
        "marks": 90
    }
]
```

---

# ▶️ How to Run

1. Clone the repository.

```bash
git clone <repository-url>
```

2. Open the project folder.

3. Run the program.

```bash
python main.py
```

---

# 📋 Sample Menu

```text
=========================================
      STUDENT MANAGEMENT SYSTEM
=========================================

1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Filter Students
7. Total Students
8. Exit
```

---

# 🧪 Exception Handling

The project handles the following exceptions:

* Duplicate Student ID
* Invalid Age
* Invalid Marks
* Student Not Found
* File Not Found
* Invalid Input (`ValueError`)

---

# 🚀 Future Improvements

* Graphical User Interface (Tkinter/PyQt)
* Database Integration (MySQL/SQLite)
* Login & Authentication
* Export Records to CSV/Excel
* Student Attendance Management

---

# 👨‍💻 Author

**Name:** Sumit

---

# 📄 License

This project is created for educational purposes.
