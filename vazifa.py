# 1-topshiriq
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}")
class Car(Vehicle):
    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.seats = seats
    def info(self):
        super().info()
        print(f"Seats: {self.seats}")

v1 = Vehicle("CHevrolet", "Malibu")
c1 = Car("BMW", "m5 f90 competition", 4)

v1.info()
c1.info()

# 2-topshiriq

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def info(self):
        print(f"Name: {self.name}, Salary: {self.salary}")

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department
    def info(self):
        super().info()
        print(f"Department: {self.department}")

e1 = Employee("Jahongir", 500000)
m1 = Manager("Ali", 700000, "Sotuvchilar")

e1.info()
m1.info()

# 3-topshiriq

class shape:
    def __init__(self, area):
        self.area = area
    def info(self):
        print("Maydon hisoblanmadi")

class Rectangle(shape):
    a = int(input("To'rtburchakning uzunligini kiriting: "))
    b = int(input("To'rtburchakning kengligini kiriting: "))
    def __init__(self, area):
        super().__init__(area)
        self.area = self.a * self.b
    def info(self):
        print(f"To'rtburchakning maydoni: {self.area}")

s1 = shape(0)
s1.info()

r1 = Rectangle(0)
r1.info()