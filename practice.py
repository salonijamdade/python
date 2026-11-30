# def analyze_marks(*args):
#     if not args:
#         print("list is empty")
#         return

#     for i in args:
#         if i<0 or i>100:
#             print("invalid marks")
#             return
#     highest=max(args)
#     lowest=min(args)
#     total=sum(args)
#     avg_marks=total/len(args)
#     above_75=0
#     for i in args:
#         if i>75:
#             above_75+=1
#     print("highest marks:",highest)
#     print("lowest marks:",lowest)
#     print("total marks:",total)
#     print("average marks:",avg_marks)
#     print("number of students above 75 marks:",above_75)

# marks=[88,90,79,58,70,89,87,20,58,40,89,25]
# print(analyze_marks(*marks))


# import math
# import random
# n=int(input("enter a number"))
# fact=math.factorial(n)
# rand_int=random.randint(1,100)
# power=math.pow(n,2)
# print("factorial of",n,"is",fact)
# print("random integer between 1 and 100 is",rand_int)
# print("square of",n,"is",power)


# from functools import reduce 

# numbers = [12, 15, 20, 25, 30, 35, 40, 45]
# add_five=list(map(lambda x:x+5,numbers))
# print(add_five)

# divisible=list(filter(lambda x:x%5==0,numbers))
# print(divisible)

# product=reduce(lambda x,y:x*y,numbers)
# print(product)

# from functools import reduce
# salary = [15000, 25000, 35000, 45000, 55000]

# increment=list(map(lambda x:round(x*1.10,2),salary))
# print(increment)

# greater=list(filter(lambda x:x>30000,increment))
# print(greater)

# total=reduce(lambda x,y:x+y,increment)
# print(total)

# def execution_time(func):
#     def wrapper(*args):
#         print("execution started")
#         func(*args)
#         print("execution ended")

#     return wrapper

# @execution_time
# def calculate_sum(n):
#     total=0
#     while n>0:
#         digit=n%10
#         total+=digit
#         n=n//10
#     print("sum of digits:",total)

# sum=int(input("enter a number"))
# calculate_sum(sum)

# def chech_access(func):
#     def wrapper(username):
#         if username=="admin":
#             func()
#         else:
#             print("access denied")

#     return wrapper

# @chech_access
# def display_dashboard():
#     print("welcome to the dashboard")

# username=input("enter your username:")
# display_dashboard(username)


# def log_function(func):
#     def wrapper(*args,**kwargs):
#         print("function is called")
#         func(*args,**kwargs)
#         print("function execution completed")

#     return wrapper

# @log_function
# def student_details(name,roll_no):
#     print("student name:",name)
#     print("roll number:",roll_no)

# # student_name=input("enter student name:")
# # student_roll_no=int(input("enter student roll number:"))
# student_details("saloni",110)

# def even_number(n):
#     for i in range(10):
#         if n%2==0:
#             yield n
#             n+=2
# for i in even_number(2):
#     print(i)
    
# from threading import Thread
# from time import sleep
# def task():
#     for i in range(3):
#         print(i)
#         sleep(1)
#     # print("thread is running")
# def alpha():
#     for ch in ['a','b','c','d']:
#         print(ch)
#         sleep(2)

# t=Thread(target=task)
# t1=Thread(target=alpha)

# t.start()
# t1.start()
# t.join()
# t1.join()
# print("main program")

# from threading import Thread
# from time import sleep

# def task():
#     for i in range(3):
#         print(i)
#         sleep(1)
# def alpha():
#     for i in ['a','b','c','d']:
#         print(i)
#         sleep(1)
# t1=Thread(target=task)
# t2=Thread(target=alpha)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# from threading import Thread
# from time import sleep

# def square(num):
#     print(f"square:{num*num}")
#     sleep(1)
# def cube(num):
#     print(f"cube:{num*num*num}")

# t1=Thread(target=square,args=(2,))
# t2=Thread(target=cube,args=(2,))
# t1.start()
# t2.start()
# t1.join()
# t2.join()



