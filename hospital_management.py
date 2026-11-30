# Easy – 10 Marks
# Q1. Create a Patient class with a constructor (5 marks).

# Include:
# - Patient ID
# - Patient Name
# - Age
# - Consultation Fee
# Q2. Create two patient objects and display their details (5 marks).
# Moderate – 25 Marks
# Q3. Implement Getter and Setter for Consultation Fee (5 marks).
# - Make consultation fee a private data member.
# - Use getter and setter methods.
# Q4. Create a Hospital container class to store multiple Patient objects (5 marks).
# - Create an empty list.
# - Add patients to the list.
# - Display all patient details.
# Q5. Implement operator overloading using __add__() (3 marks).

# - Add the consultation fees of two patients.

# Q6. Implement operator overloading using __gt__() (3 marks).
# - Compare the consultation fees of two patients.
# - Display which patient has a higher consultation fee.
# Q7. Handle invalid consultation fees using exception handling (3 marks).
# - Fee cannot be negative.
# - Raise a ValueError for invalid fees.
# Q8. Implement static method and class method (3 marks).
# - Static method: Validate patient age (age must be between 0 and 120).
# - Class method: Create a Patient object using a tuple containing patient details.
# Q9. Implement a decorator (3 marks).

# - Display a message before and after calculating the patient's total bill.
# Difficult – 15 Marks
# Q10. Create a bill.py module and import it (5 marks).

# Create a function to calculate the total bill.

# Example:
# - Consultation Fee = ₹500
# - Medicine Charges = ₹300
# - Total Bill = ₹800
# Q11. Implement inheritance and method overriding (5 marks).
# - Create Patient and EmergencyPatient classes.
# - EmergencyPatient inherits from Patient.
# - Override the bill calculation method.
# - Emergency patients have an additional emergency charge of ₹1,000.
# Q12. Generate a patient report using multithreading (5 marks).
# - Create a function to generate a patient report.
# - Use threading.Thread().
# - Use sleep() to simulate report generation.
# - Use start() and join().


import threading
from time import sleep,time
import fee


def my_decorator(func):
    def wrapper(self):
        print("fee calculation started")
        result=func(self)
        print("fee calcution completed")
        return result
    return wrapper

class paitent:
    def __init__(self,pid,name,age,consultFee,medicine):
        self.validate_fee(consultFee)
        self.validate_age(age)
        self.pid=pid
        self.name=name
        self.age=age
        self.__consultFee=consultFee
        self.medicine=medicine

    @staticmethod
    def validate_fee(consultFee):
        if consultFee<0:
            raise ValueError("invalid amt")

    @staticmethod
    def validate_age(age):
        if age < 0 or age > 120:
            raise ValueError("Invalid age")

    @classmethod
    def create_paitent(cls,data):
        return cls(data[0],data[1],data[2],data[3],data[4])

    def get_fee(self):
        return self.__consultFee

    def set_fee(self,consultFee):
        self.validate_fee(consultFee)
        self.__consultFee=consultFee

    def display(self):
        print("paitent id:",self.pid)
        print("paitent name: ",self.name)
        print("paitent age: ",self.age)
        print("consultation fee",self.__consultFee)
        print("medicine fee",self.medicine)

    def __add__(self, other):
        return self.__consultFee + other.__consultFee

    def __gt__(self, other):
        return self.__consultFee > other.__consultFee
    
    @my_decorator
    def bill_calc(self):
        return fee.bill_calc(self.get_fee(),self.medicine)

class hospital:
    def __init__(self):
        self.paitents=[]

    def add_paitent(self,paitent):
        self.paitents.append(paitent)

    def display_paitent(self):
        for i in self.paitents:
            i.display()


class em_paitent(paitent):
    @my_decorator
    def bill_calc(self):
        total=fee.bill_calc(self.get_fee(),self.medicine)+1000
        return total


def report_gen(a):
    print("report is generating")
    sleep(2)
    for i in a.paitents:
        i.display()
    


try:
    p1 = paitent(101, "Saloni", 20, 2000, 500)
    p2 = paitent(102, "Sae", 23, 6000, 500)
    p3 = paitent(103, "Bruno", 2, 2000, 500)

    print("Patient Details")
    p1.display()
    p2.display()
    p3.display()

    print("\nGetter and Setter")
    print("Old Fee:", p1.get_fee())
    p1.set_fee(3000)
    print("New Fee:", p1.get_fee())

    print("\nOperator Overloading")
    print("Combined Fee:", p1 + p2)

    if p1 > p2:
        print(p1.name, "has higher fee")
    else:
        print(p2.name, "has higher fee")

    print("\nClass Method")
    p4 = paitent.create_paitent((104, "Priya", 25, 1000, 300))
    p4.display()

    print("\nHospital Container")
    h1 = hospital()
    h1.add_paitent(p1)
    h1.add_paitent(p2)
    h1.add_paitent(p3)

    print("\nNormal Patient Bill")
    print(p1.bill_calc())

    print("\nEmergency Patient")
    e1 = em_paitent(105, "Sally", 20, 10000, 1500)
    e1.display()
    h1.add_paitent(e1)

    print("Emergency Bill:", e1.bill_calc())

    print("\nMultithreading")
    t1 = threading.Thread(target=report_gen, args=(h1,))
    t1.start()
    t1.join()

except ValueError as e:
    print("Error:", e)

finally:
    print("Program completed")
