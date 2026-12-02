# 🎓 University Management System

A simple **University Management System** developed using Python. This project demonstrates Object-Oriented Programming (OOP) concepts by managing students, teachers, courses, and enrollments.

## ✨ Features

- 👨‍🎓 **Add Student** – Register new students.
- 👨‍🏫 **Add Teacher** – Register new teachers.
- 📚 **Add Course** – Create courses and assign teachers.
- 📝 **Enroll Student** – Enroll students in courses.
- ❌ **Remove Enrollment** – Remove students from courses.
- 🔍 **Find Student** – Search for students using their ID.
- 🔍 **Find Teacher** – Search for teachers using their ID.
- 🔍 **Find Course** – Search for courses using their ID.
- 📋 **Show Students** – Display all registered students.
- 👥 **Show Teachers** – Display all registered teachers.
- 📖 **Show Courses** – Display all available courses.
- 🧾 **Show Enrollments** – Display student course registrations.

## 🛠️ Technologies Used

- 🐍 Python
- 🧱 Object-Oriented Programming (OOP)
- 📦 Python Modules
- 🧬 Inheritance
- 🔒 Encapsulation
- 🎭 Polymorphism
- 🏷️ Properties and Setters
- 🗃️ Dataclasses
- ⚙️ Class Methods
- 🔧 Dunder Methods (`__str__`, `__len__`)

## 📁 Project Structure

```text
UniversitySystem/
│
├── models/
│   ├── __init__.py
│   ├── person.py
│   ├── student.py
│   ├── teacher.py
│   ├── course.py
│   └── enrollment.py
│
├── university.py
├── main.py
└── README.md
```

## 🚀 How to Run

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd UniversitySystem
```

3. Run the application:

```bash
python main.py
```

## 🎯 OOP Concepts

This project helps demonstrate several important Python concepts:

- **Inheritance:** Student and Teacher inherit from Person.
- **Encapsulation:** Private attributes protect internal data.
- **Dataclasses:** Course and Enrollment use dataclasses.
- **Class Methods:** Track the total number of students and teachers.
- **Properties:** Access and update private attributes.
- **Dunder Methods:** `__str__()` and `__len__()` customize object behavior.
- **Composition:** University manages students, teachers, courses, and enrollments.

## 🎓 Project Purpose

The main purpose of this project is to improve Python programming skills, practice Object-Oriented Programming, and understand how different classes interact in a university management system.

---

⭐ **Developed with Python**
