# import threading
# from time import sleep,time
from datetime import datetime

def salary_decorator(func):
    def wrapper(self):
        print("salary calculation started")
        result=func(self)
        print("salary calcution completed")
        return result
    return wrapper


class employee:
    def __init__(self,eid,name,bsalary,join_date):
        self.eid=eid
        self.name=name
        self.__bsalary=bsalary
        self.join_date=datetime.today()

        if bsalary<=0:
            raise ValueError("invalid salary amt")

    def get_salary(self):
        return self.__bsalary

    def set_salary(self,bsalary):
        if bsalary<=0:
            raise ValueError("invalid salary")
        self.__bsalary=bsalary

    def display(self):
        print("Employee ID: ",self.eid)
        print("Employee Name: ",self.name)
        print("employee salary: ",self.__bsalary)
        print("Joinning date: ",self.join_date)

    @salary_decorator
    def net_salary(self):
        hra=6000
        da=3000
        deduction=2000
        total=self.__bsalary+hra+da-deduction
        return total

    def __add__(self,other):
        if not isinstance(other,employee):
            raise TypeError("can add only 2 employees")

        return self.get_salary()+other.get_salary()

class manager(employee):
    @salary_decorator
    def calculate_salart(self):
        salary=self.get_salary()
        hra=salary*0.20
        da=salary*0.10
        deduction=salary*0.05
        bonus=salary*0.15
        total=salary+hra+da+bonus-deduction
        return total

    


    