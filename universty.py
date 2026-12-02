from models.student import Student
from models.teacher import Teacher
from models.course import Course
from models.enrollment import Enrollment


class University:
    def __init__(self, name):
        self.name = name

        self.students = []
        self.teachers = []
        self.courses = []
        self.enrollments = []


    def addStudent(self, student):
        if student not in self.students:
            self.students.append(student)
            print("Student added successfully.")
        else:
            print("Student already exists.")

    def addTeacher(self, teacher):
        if teacher not in self.teachers:
            self.teachers.append(teacher)
            print("Teacher added successfully.")
        else:
            print("Teacher already exists.")

    def addCourse(self, course):
        if course in self.courses:
            print("Course already exists")
            return

        if course.teacher not in self.teachers:
            print("Teacher does not exist in this university")
            return

        self.courses.append(course)
        course.teacher.courses.append(course)

        print("Course added successfully!")


    def searchStudent(self, studentID):
        for s in self.students:
            if s.studentID == studentID:
                return s
        return None


    def searchTeacher(self, teacherID):
            for t in self.teachers:
                if t.teacherID == teacherID:
                    return t
            return None


    def searchCourse(self, courseID):
                for c in self.courses:
                    if c.courseID == courseID:
                        return c
                return None


    def enrollStudent(self, studentID, courseID):
        student = self.searchStudent(studentID)
        course = self.searchCourse(courseID)

        if student is None:
            print("Student not found.")
            return

        if course is None:
            print("Course not found.")
            return
        
        for e in self.enrollments:
            if e.student == student and e.course == course:
                print("Student is already enrolled in this course.")
                return

        course.addStudent(student)
        enrollment = Enrollment(student, course)
        self.enrollments.append(enrollment)
        print("Student enrolled in course successfully.")


    def removeEnrollment(self, studentID, courseID):
        student = self.searchStudent(studentID)
        course = self.searchCourse(courseID)

        if student is None:
            print("Student not found.")
            return

        if course is None:
            print("Course not found.")
            return

        enrollment_to_remove = None
        for e in self.enrollments:
            if e.student == student and e.course == course:
                enrollment_to_remove = e
                break

        if enrollment_to_remove is None:
            print("Enrollment not found.")
            return

        course.removeStudent(student)
        self.enrollments.remove(enrollment_to_remove)
        print("Enrollment removed successfully.")


    def showStudents(self):
        if not self.students:
            print("No students in the university.")
            return

        for student in self.students:
            print(student)


    def showTeachers(self):
        if not self.teachers:
            print("No teachers in the university.")
            return

        for teacher in self.teachers:
            print(teacher)


    def showCourses(self):
        if not self.courses:
            print("No courses in the university.")
            return

        for course in self.courses:
            print(course)


    def showEnrollments(self):
        if not self.enrollments:
            print("No enrollments in the university.")
            return

        for enrollment in self.enrollments:
            print(enrollment.getInfo())