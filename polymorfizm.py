# class Hayvon:
#     def ovoz(self):
#         print("Hayvon ovoz chiqarmoqda")

# class It(Hayvon):
#     def ovoz(self):
#         print("It: Vov-vov!")

# class Mushuk(Hayvon):
#     def ovoz(self):
#         print("Mushuk: Miyav-miyav!")

# h1 = Hayvon()
# i1 = It()
# m1 = Mushuk()
# h1.ovoz()
# i1.ovoz()   
# m1.ovoz()
# ---------------------------------------------------------------------------------------------------------
# class shape:
#     def __init__(self,a,b):
#         self.a = a
#         self.b = b
#         print("Maydon hisoblanmadi")

# class Rectangle(shape):
#     def __init__(self,a,b):
#         super().__init__(a,b)
#         self.area = self.a * self.b
#     def info(self):
#         print(f"To'rtburchakning maydoni: {self.area}")

# class triangle(shape):
#     def __init__(self,a,b,c):
#         super().__init__(a,b)
#         self.c = c
#         self.perimeter = self.a + self.b + self.c
#     def info(self):
#         print(f"Uchburchakning perimetri: {self.perimeter}")
# ---------------------------------------------------------------------------------------------------------
# class animal:
#     def move(self):
#         print("Hayvon harakat qilmoqda")

# class bird(animal):
#     def move(self):
#         print("Qush harakat qilmoqda")

# class fish(animal):
#     def move(self):
#         print("Baliq suzyapti")

# a1 = animal()
# a2 = bird()
# a3 = fish()
# a1.move()
# a2.move()
# a3.move()

# ------------------------------------------------------------------------------------------------------------------------------
# ------------------------------------------------------------------------------------------------------------------------------
# UY ISHI 
# ------------------------------------------------------------------------------------------------------------------------------
# ------------------------------------------------------------------------------------------------------------------------------
# 1-topshiriq
class Animal:
    def move(self):
        print("Hayvon harakat qilmoqda")

class Bird(Animal):
    def move(self):
        print("Qush uchmoqda")

class Fish(Animal):
    def move(self):
        print("Baliq suzyapti")

a1 = Animal()
a2 = Bird()
a3 = Fish()

a1.move()
a2.move()
a3.move()
# ------------------------------------------------------------------------------------------------------------------------------
# 2-topshiriq
class Vehicle:
    def fuel(self):
        print("Transport vositasi yonilg'i ishlatadi")
class Car(Vehicle):
    def fuel(self):
        print("Mashina benzin ishlatadi")

class Bike(Vehicle):
    def fuel(self):
        print("Motosikl benzin ishlatadi")

t1 = Vehicle()
t2 = Car()  
t3 = Bike()

t1.fuel()
t2.fuel()
t3.fuel()
# ------------------------------------------------------------------------------------------------------------------------------
# 3-topshiriq
class Shape:
    def area(self):
        print("Shaklning maydoni hisoblanmoqda")
    def perimeter(self):
        print("Shaklning perimetri hisoblanmoqda")

class Rectangle(Shape):
    a = int(input("To'rtburchakning birinchi tomonini kiriting: "))
    b = int(input("To'rtburchakning ikkinchi tomonini kiriting: "))
    def area(self):
        print("To'rtburchakning maydoni: ", self.a * self.b)
    def perimeter(self):
        print("To'rtburchakning perimetri: ", 2 * (self.a + self.b))

class Triangle(Shape):
    a = int(input("Uchburchakning birinchi tomonini kiriting: "))
    b = int(input("Uchburchakning ikkinchi tomonini kiriting: "))
    c = int(input("Uchburchakning uchinchi tomonini kiriting: "))
    p = (a + b + c)/2
    
    def area(self):
        if (self.a + self.b > self.c) and (self.a + self.c > self.b) and (self.b + self.c > self.a):
            print("Uchburchakning maydoni: ", (self.p * (self.p - self.a) * (self.p - self.b) * (self.p - self.c)) ** 0.5)
        else:
            print("Uchburchak hosil bo'lmaydi")
    
    def perimeter(self):
        print("Uchburchakning perimetri: ", self.a + self.b + self.c)

sh1 = Shape()
sh2 = Rectangle()
sh3 = Triangle()

sh1.area()
sh1.perimeter()

sh2.area()
sh2.perimeter()

sh3.area()
sh3.perimeter()