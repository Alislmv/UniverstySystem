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
        pass