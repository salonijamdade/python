# string=input("enter one string")
# count={}
# for n in range (len(string)):
#     if string[n] not in count:
#         count[string[n]]=1
#     else:
#         count[string[n]]+=1

# print(count)
    

# list=[10,20,58,40,50,60,90,100,100]
# highest=0
# second_high=0
# for i in list:
#     if i>highest:
#         second_high=highest
#         highest=i
#     elif i>second_high and i<highest:
#         second_high=i

# for i in list:
#     if highest>i:
#         second_high=i
# print(highest)
# print(second_high)


# list=[10,20,50,40,50,20,90,100,100]

# sorted=[]

# for i in list:
#     if i not in sorted:
#         sorted.append(i)

# print(sorted)


# list=[1, 3, 6, 8, 9]

# sorted=[]

# for i in list:
#     if i%3==0:
#         square=i*i
#         sorted.append(square)

# print(sorted)


# n=20

# for i in range(2,n+1):
#     prime=True
#     for j in range(2,i):
#         if i%j==0:
#             prime=False
#             break
#     if prime:
#         print(i)

# def total(*args):
#     sum=0
#     for i in args:
#         sum+=i
#     return sum

# print(total(10,20,40))


# n=int(input("enter one number"))
# a=0
# b=1
# for i in range(n):
#     print(a)
#     c=a+b
#     a=b
#     b=c

# str=input("enter one sentence")

# list=str.split()

# dict={}

# for i in list:
#     if i not in dict:
#         dict[i]=1
#     else:
#         dict[i]+=1

# for word in dict:
#     if dict[word]>1:
#         print(word,dict[word])



# print(dict)

# n=100

# for i in range(n):
#     if i%2==0:
#         print(i)

# n=55574
# total=0
# while n>0:
#     digit=n%10
#     total+=digit
#     n=n//10
#     print(digit)


# n=34856
# reversed=0
# while n>0:
#     digit=n%10
#     reversed=reversed*10+digit
#     n=n//10

# print(reversed)

# n=6

# for i in range(2,n+1):
#     prime=True
#     for j in range(2,i):
#         if i%j==0:
#             prime=False
#             break

# print(prime)

# n=2

# for j in range(1,10):
#         table=n*j
#         if table%5==0:
#             continue
#         print(table)

# n=666444888
# count=0
# while n>0:
#     digit=n%10
#     count+=1
#     n=n//10

# print(count)

# n=666444888
# st=str(n)
# print(len(st))

# n=3

# fact=1
# while n>0:
#     fact=fact*n
#     n=n-1
# print(fact)

# for i in range(1,n+1):
#     fact=fact*i

# print(fact)

# n=40
# if n%3==0 and n%5==0:
#     print("yes")
# else:
#     print("no")

# n=int(input("enter one number"))

# if n>10 and n<50:
#     print("yes")
# else:
#     print("no")

# n=int(input("enter one number"))
# m=int(input("enter one number"))
# reminder=n-(n//m)*m
# print(reminder)

# x = 0
# print(x or 10)
# print(x and 10)
# print(5 or 10)
# print(5 and 10)

# n=input("enter one string")
# count=0
# for i in range(len(n)):
#     # if n[i] in ["a","e","i","o","u"]:
#     if n[i] in "aeiou":
#         count+=1
# print(count)

# for i in range(1,10):
#     if (i%3==0) != (i%5==0):
#         print(i)

# def sum(n):
#     sum=0
#     while n>0:
#         digit=n%10
#         if digit%2==0:
#             sum=sum+digit
#         n=n//10
#     return sum

# print(sum(455227))

# n=input("enter one sentence")
# sorted=n.split()
# result=[]
# for i in sorted:
#     result.append(i[::-1])
# print(result)

        
# n="mississippi"
# dict={}
# for i in range(len(n)):
#     if n[i] not in dict:
#         dict[n[i]]=1
#     else:
#         dict[n[i]]+=1
# print(dict)


# d1 = {'a': 10, 'b': 20}
# d2 = {'b': 5, 'c': 7}

# d=d1.copy()

# for i in d2:
#     if i in d:
#         d[i]+=d2[i]
#     else:
#         d[i]=d2[i]
# print(d)

# students = {
#     "Asha": 85,
#     "Riya": 95,
#     "Neha": 75,
#     "Priya": 88,
#     "Rahul": 65
# }

# highest=0
# for name,marks in students.items():
#     if marks>highest:
#         highest=marks
# print(highest)


# a={'a': 1, 'b': 2, 'c': 1}
# b={}
# for name,count in a.items():
#     if count not in b:
#         b[count]=[]
#     b[count].append(name)
# print(b)

# def area(leng,breadth=5):
#     return leng*breadth
# print(area(5))

# def avg(*args):
#     return sum(args)/len(args)
# print(avg(1,2,3,4,5))

# def avg(students):
#     avg=sum(students.values())/len(students)
#     result=[]
#     print(avg)
#     for name,values in students.items():
#         if values>avg:
#             result.append(name)
#     return result

# students = {
#     "Asha": 85,
#     "Riya": 95,
#     "Neha": 75,
#     "Priya": 88,
#     "Rahul": 65
# }

# print(avg(students))


# a=[3,2,3,4,5,6,7,8]
# min =a[0]
# max=a[0]
# for i in a:
#     if i>max:
#         max=i
#     if min>i:
#         min=i

# print(min)
# print(max)

# a=[3,2,3,4,8,6,7,8]
# max =a[0]
# second=None
# for i in a:
#     if max<i:
#         second=max
#         max=i
#     elif i!=max and (second is None or i>second):
#         second=i

# print(max)
# print(second)

# a = [1, 2, 3, 4, 5]
# b = [3, 4, 5, 6, 7]

# common = []

# for i in a:
#     if i in b and i not in common:
#         common.append(i)
# print(common)

# a = [10, 20, 30, 40]

# for i in range(len(a)//2):
#     temp=a[i]
#     a[i]=a[len(a)-1-i]
#     a[len(a)-1-i]=temp

# print(a)

# a="saloni"
# rev=""
# for i in a:
#     rev=i+rev
# if a==rev:
#     print("is palindrom")
# else:
#     print("is not palindrom")
# print(rev)

# a="saloni"
# count=0
# consonants=0
# for i in a.lower():
#     if a.isalpha():
#         if i in "aeiou":
#             count+=1
#         else:
#             consonants+=1

# print(count)
# print(consonants)

# a="hello My Name IS saloni#$%32"

# upper = 0
# lower =0
# digits =0
# special = 0
# for i in a.strip():
#     if i.isupper():
#         upper+=1
#     elif i.islower():
#         lower+=1
#     elif i.isdigit():
#         digits+=1
#     else:
#         special+=1

# print("Uppercase:", upper)
# print("Lowercase:", lower)
# print("Digits:", digits)
# print("Special:", special)

# n=input("enter one sentence")
# sorted=n.split()
# result=[]
# for i in sorted:
#     rev=""
#     for ch in i:
#         rev=ch+rev
#     result.append(rev)
# print(" ".join(result))


# a="my namee is saloni jamdade"
# sorted=a.split()
# longest=sorted[0]
# for i in sorted:
#     if len(i)>len(longest):
#         longest=i

# print(longest)

# def gen():
#     yield 10
#     yield 20
#     yield 30

# g = gen() 

# print(next(g))
# print(next(g))
# print(next(g))

# def numbers():
#     for i in range(1,5):
#         yield i*2
# for n in numbers():
#     print(n)

# def sum(**kwargs):
#     for name,marks in kwargs.items():
#         print(name,marks)

        
# sum(saloni=77,sae=88)

