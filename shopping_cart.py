import threading
from time import sleep,time
import discount

class product:
    def __init__(self,pid,name,price):
        self.pid=pid
        self.name=name
        self.__price=price

        if price <= 0:
            raise ValueError("invalid price")

    def get_price(self):
        return self.__price

    def set_price(self,price):
        if price <=0:
            raise ValueError("invalid price")
        self.__price=price

    def display(self):
        print("product id:",self.pid)
        print("product name: ",self.name)
        print("product price: ",self.__price)

    def __add__(self,other):
        return self.__price+other.__price

    def __eq__(self,other):
        return self.__price==other.__price


class shoppingcart:
    def __init__(self):
        self.products=[]

    def add_prod(self,product):
        self.products.append(product)

    def display_cart(self):
        for p in self.products:
            p.display()

class premium_prod(product):
    def calculate_discount(self):
        return self.get_price()*0.80




p1 = product(101, "Laptop", 50000)
p2 = product(102, "Mobile", 20000)

print("Product Details:")
p1.display()
p2.display()

print("\nGetter and Setter:")
print("Old Price:", p1.get_price())
p1.set_price(55000)
print("Updated Price:", p1.get_price())

print("\nShopping Cart:")
cart = shoppingcart()
cart.add_prod(p1)
cart.add_prod(p2)
cart.display_cart()

print("\nOperator Overloading:")
print("Total Price:", p1 + p2)
print("Are prices equal?", p1 == p2)

print("\nException Handling:")
try:
    p1.set_price(-5000)
except ValueError as e:
    print("Error:", e)

print("\nModule:")
print("Discounted Price:", discount.calculate_discount(50000))

print("\nInheritance and Method Overriding:")
p3 = premium_prod(103, "Premium Laptop", 50000)

print("Normal Product Discount:", p1.calculate_discount())
print("Premium Product Discount:", p3.calculate_discount())

print("\nThreading:")

def generate_report():
    print("Report generation started")
    time.sleep(3)
    print("Shopping report generated successfully")

t1 = threading.Thread(target=generate_report)

t1.start()
t1.join()

print("Main program completed")
