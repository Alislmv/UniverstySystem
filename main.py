from universty import University
from models.student import Student
from models.teacher import Teacher
from models.course import Course
from models.enrollment import Enrollment
from models.person import Person


university = University("BDU")

def startApp():
    while True:
        print(f"""

        ===============================================
        Welcome to {university.name} University Management System
        ===============================================

        1. Add Student
        2. Add Teacher
        3. Add Course
        4. Enroll Student
        5. Remove Enrollment
        6. Show Students
        7. Show Teachers
        8. Show Courses
        9. Show Enrollments

        0. Exit
        """)

        try:
            choice = input("Enter your choice: ")

            if choice == "1":
                name = input("Enter student's name: ")
                surname = input("Enter student's surname: ")
                age = int(input("Enter student's age: "))
                studentID = input("Enter student's ID: ")
                scholarShip = float(input("Enter student's scholarship amount: "))

                student = Student(name, surname, age, studentID, scholarShip)
                university.addStudent(student)

            elif choice == "2":
                name = input("Enter teacher's name: ")
                surname = input("Enter teacher's surname: ")
                age = int(input("Enter teacher's age: "))
                teacherID = input("Enter teacher's ID: ")
                salary = float(input("Enter teacher's salary: "))

                teacher = Teacher(name, surname, age, teacherID, salary)
                university.addTeacher(teacher)

            elif choice == "3":
                courseID = input("Enter course ID: ")
                title = input("Enter course title: ")
                teacherID = input("Enter teacher's ID for this course: ")

                teacher = university.searchTeacher(teacherID)
                if not teacher:
                    print("Teacher not found. Please add the teacher first.")
                    continue

                course = Course(courseID, title, teacher)
                university.addCourse(course)

            elif choice == "4":
                studentID = input("Enter student's ID to enroll: ")
                courseID = input("Enter course ID to enroll in: ")

                student = university.searchStudent(studentID)
                if not student:
                    print("Student not found.")
                    continue

                course = university.searchCourse(courseID)
                if not course:
                    print("Course not found.")
                    continue

                enrollment = Enrollment(student, course)
                university.enrollments.append(enrollment)
                course.addStudent(student)

                print(f"Student enrolled successfully.")

            elif choice == "5":
                studentID = input("Enter student's ID to remove enrollment: ")
                courseID = input("Enter course ID to remove enrollment from: ")

                student = university.searchStudent(studentID)
                if not student:
                    print("Student not found.")
                    continue

                course = university.searchCourse(courseID)
                if not course:
                    print("Course not found.")
                    continue

                enrollmentToRemove = None
                for enrollment in university.enrollments:
                    if enrollment.student == student and enrollment.course == course:
                        enrollmentToRemove = enrollment
                        break

                if enrollmentToRemove:
                    university.enrollments.remove(enrollmentToRemove)
                    course.removeStudent(student)
                    print(f"Enrollment removed successfully.")
                else:
                    print("Enrollment not found.")

            elif choice == "6":
                if not university.students:
                    print("No students found.")
                else:
                    for student in university.students:
                        print(student)

            elif choice == "7":
                if not university.teachers:
                    print("No teachers found.")
                else:
                    for teacher in university.teachers:
                        print(teacher)

            elif choice == "8":
                if not university.courses:
                    print("No courses found.")
                else:
                    for course in university.courses:
                        print(course)


            elif choice == "9":
                if not university.enrollments:
                    print("No enrollments found.")
                else:
                    for enrollment in university.enrollments:
                        print(enrollment.getInfo())

            elif choice == "0":
                print("Exiting...")
                break

            else:
                print("Invalid choice.")

        except Exception as e:
            print(e)