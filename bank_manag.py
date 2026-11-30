# 5. Banking Management System
# A bank wants to manage customer accounts and perform deposits and withdrawals.
# 50 Marks
# Easy (10 Marks)
# 1. Create a BankAccount class with a constructor (5).
#    - Account Number
#    - Account Holder Name
# 2. Create an object and display account details (5).
# Moderate (25 Marks)
# 3. Implement Getter and Setter for balance (5).
# 4. Create deposit and withdrawal methods (5).
# 5. Create a Bank container class to store multiple accounts (5).
# 6. Handle insufficient balance using Exception Handling (5).
# 7. Store transaction date using datetime (5).
# Difficult (15 Marks)
# 8. Create a interest.py module and import it (5).
# 9. Implement BankAccount and SavingsAccount inheritance and override interest calculation (5).
# 10. Generate transaction reports using multithreading (5).

import threading
from time import sleep,time
from datetime import datetime
import interest


class BankAccount:
    def __init__(self,acc_no,acc_name,balance):
        if balance<=0:
            raise ValueError("invalid")
        self.acc_no=acc_no
        self.acc_name=acc_name
        self.__balance=balance
        self.transaction=[]


        

    def get_balance(self):
        return self.__balance

    def set_balance(self,balance):
        if balance<=0:
            raise ValueError("invalid")

        self.__balance=balance

    def display(self):
        print("acc name",self.acc_name)
        print("acc no",self.acc_no)
        print("acc balance",self.__balance)

    def deposit(self,amt):
        if amt<=0:
            raise ValueError("invalid deposite amt")
        
        self.__balance+=amt
        trans_date=datetime.today()
        self.transaction.append(("deposite",amt,trans_date))

        print("deposited",amt)
        print("transaction date",trans_date)

    def withdrawal(self,amt):
        if amt<=0:
            raise ValueError("invalid amt")

        if self.__balance<=0:
            raise ValueError("low balance")
        self.__balance-=amt
        trans_date=datetime.today()
        self.transaction.append(("withdraw",amt,trans_date))

        print("withdrawal",amt)
        print("transaction date",trans_date)

    def calculate_interest(self):
        return interest.calculate_interest(self.__balance)

class savingaccount(BankAccount):
    def calculate_interset(self):
        balance=self.get_balance()
        interest=balance*0.06
        return interest


class Bank:
    def __init__(self):
        self.accounts=[]

    def add_acc(self,account):
        self.accounts.append(account)


    def display_acc(self):
        for i in self.accounts:
            i.display()

def generate_report(account):
    print("report",account.acc_name)
    sleep(3)
    print("transaction report",account.acc_name)
    for i in account.transaction:
        print(i)

    print("report generated succesfully")


try:
    a1=BankAccount(101,"saloni",30000)
    a2=BankAccount(102,"sae",50000)
    a3=BankAccount(103,"brunoi",80000)

    a1.deposit(4000)
    a2.withdrawal(1000)

    a3.deposit(10000)

    print("normal account interest")
    print(a1.calculate_interest())

    s1=savingaccount(104,"smita",90000)
    print("savings account interest")
    print(s1.calculate_interest())

    print("bank container")
    b1=Bank()
    b1.add_acc(a1)
    b1.add_acc(a2)
    b1.add_acc(a3)
    b1.display_acc()


    print("\nMultithreading:")

    t1 = threading.Thread(target=generate_report, args=(a1,))
    t2 = threading.Thread(target=generate_report, args=(a2,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

except ValueError as e:
    print("Error:",e)

finally:
    print("\nbanking programming completed")




