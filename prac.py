# class student:
#     def __init__(self,rollno,name,marks):
#         self.rollno=rollno
#         self.name=name
#         self.__marks=marks
#     def display(self):
#         print("Roll No: ",self.rollno,end=" ")
#         print("Name: ",self.name)
#     def get_rollno(self):
#         return self.__rollno
#     def get_marks(self):
#         return self.__marks
#     def calculate_marks(self):
#         if self.__marks >= 90:
#             return "A"
#         elif self.__marks>=75:
#             return "B"
#         elif self.__marks>=60:
#             return "C"
#         elif self.__marks>=40:
#             return "D"
#         else:
#             return "Fail"
# class department:
#     def __init__(self,dept_name):
#         self.dept_name=dept_name
#         self.students=[]
#     def add_stud(self,student):
#         self.students.append(student)
#     def display(self):
#         for students in self.students:
#             students.display()



# s1=student(11,"saloni",93)
# s1.display()
# print(s1.get_rollno())
# print(s1.get_name())
# s1.display()
# print(s1.calculate_marks())
# d1 = department("Computer Science")

# s1 = student(101, "Saloni", 85)
# s2 = student(102, "Rahul", 92)

# d1.add_stud(s1)
# d1.add_stud(s2)

# d1.display()


