# Scenario 3: Student Result Management System
# A college wants to maintain student records, calculate grades, compare student performance, and generate merit lists.

# Total: 50 Marks

# I've included the additional concepts—decorator, static method, class method, operator overloading, and container class—within the question.
# Updated question paper
# Easy (10 Marks)
# 1. Create a Student class with a constructor (5).
#    - Roll Number
#    - Name
#    - Marks
# 2. Create two student objects and display their details (5).
# Moderate (25 Marks)
# 3. Implement Getter and Setter for marks (5).
# 4. Create a Department container class to store multiple Student objects (5).
# 5. Implement operator overloading using __add__() to calculate the combined marks of two students (3).
# 6. Implement operator overloading using __gt__() to compare the marks of two students (3).
# 7. Handle invalid marks using Exception Handling (3).
# 8. Implement a static method to validate marks and a class method to create a Student object from given data (3).
# 9. Implement a decorator to display messages before and after grade calculation (3).
# Difficult (15 Marks)
# 10. Create a grade.py module and import it (5).
# 11. Implement Student and MeritStudent inheritance and override the grade calculation method (5).
# 12. Generate a merit list report using multithreading (5).

import threading
from time import sleep,time
import grade

def my_decorator(func):
    def wrapper(self):
        print("grade calcution started")
        result=func(self)
        print("grade calcution completed")
        return result
    return wrapper


class student:
    def __init__(self,roll_no,name,marks):
        self.validate_marks(marks)
        self.roll_no=roll_no
        self.name=name
        self.__marks=marks

    @staticmethod
    def validate_marks(marks):
        if marks < 0 or marks > 100:
            raise ValueError("invalid marks")

    @classmethod
    def create_student(cls,data):
        return cls(data[0],data[1],data[2])
        

    def get_marks(self):
        return self.__marks

    def set_marks(self,marks):
        self.validate_marks(marks)
        self.__marks=marks

    def display(self):
        print("Roll No:",self.roll_no)
        print("name: ",self.name)
        print("marks: ",self.__marks)

    @my_decorator
    def grade_calc(self):
        return grade.grade_calc(self.__marks)
    


class department:
    def __init__(self):
        self.students=[]

    def add_stud(self,student):
        self.students.append(student)

    def display_stud(self):
        for i in self.students:
            i.display()

class meritstudent(student):
    @my_decorator
    def grade_calc(self):
        marks=self.get_marks()+5

        if marks>100:
            marks=100

        return grade.grade_calc(marks)

def report_gen(d):
    print("report generating")
    sleep(2)
    for s in d.student:
        s.display()


try:
    s1 = student(101, "Saloni", 90)
    s2 = student(102, "Sae", 50)

    print("Student Details")
    s1.display()
    s2.display()

    print("\nGetter and Setter")
    print("Old Marks:", s1.get_marks())
    s1.set_marks(95)
    print("New Marks:", s1.get_marks())

    print("\nContainer Class")
    d1 = department()
    d1.add_stud(s1)
    d1.add_stud(s2)
    d1.display_stud()

    # print("\nOperator Overloading")
    # print("Combined Marks:", s1 + s2)

    # if s1 > s2:
    #     print(s1.name, "has more marks")
    # else:
    #     print(s2.name, "has more marks")

    print("\nClass Method")
    s3 = student.create_student((103, "Priya", 78))
    s3.display()

    print("\nGrade Calculation")
    print(s1.grade_calc())

    print("\nInheritance")
    m1 = meritstudent(104, "Aarav", 85)
    m1.display()
    print(m1.grade_calc())

    print("\nMultithreading")
    t1 = threading.Thread(target=report_gen, args=(d1,))
    t1.start()
    t1.join()

except ValueError as e:
    print("Error:", e)

finally:
    print("Program completed")
