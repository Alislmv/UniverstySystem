from student import Student
from course import Course
from dataclasses import dataclass


@dataclass
class Enrollment:
    student: Student
    courase: Course


    def getInfo(self):
        return (
            f"{self.student.name}"
            f"{self.course.title}"
        )