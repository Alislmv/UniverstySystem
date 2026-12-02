from person import Person

class Teacher(Person):
    teacherCount = 0

    def __init__(self, name, surname, age, teacherID, salary):
        super().__init__(name, surname, age)
        self.teacherID = teacherID
        self.__salary = salary
        self.courses = []

        Teacher.teacherCount += 1

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, newSalary):
        if 0 <= newSalary:
            self.__salary = newSalary
        else:
            print("Salary cannot be negative")


    def __str__(self):
        return f"ID: {self.teacherID}{super().__str__()}\nSalary: {self.__salary}"


    @classmethod
    def getTeacherCount(cls):
        return cls.teacherCount