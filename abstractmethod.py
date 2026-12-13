# from abc import ABC, abstractmethod

# class Transport(ABC):
#     @abstractmethod
#     def move(self):
#         pass

# class Car(Transport):
#     def move(self):
#         print("Mashina yo'lovchilarni tashiydi")

# class Ship(Transport):
#     def move(self):
#         print("Kema yo'lovchilarni tashiydi")

# class Train(Transport):
#     def move(self):
#         print("Poyezd yo'lovchilarni tashiydi")

# t1 = Car()
# t2 = Ship()
# t3 = Train()
# t1.move()
# t2.move()
# t3.move()
# ------------------------------------------------------------------------------------------------------------------------------
# class humocard(ABC):
#     @abstractmethod
#     def tolov(self, pull):
#         print("Pul to'landi: ", pull)

# class click(humocard):
#     def tolov(self, pull):
#         print(f"Click orqali to'landi: {pull}, kamisya: {pull * 0.02}")

# class paynet(humocard):
#     def tolov(self, pull):
#         print(f"Paynet orqali to'landi: {pull}, kamisya: {pull * 0.01}")

# class uzumbank(humocard):
#     def tolov(self, pull):
#         return super().tolov(pull)

# o1 = click()
# o2 = paynet()
# o3 = uzumbank()
# o1.tolov(10000)
# o2.tolov(25000)
# o3.tolov(300000)
# ------------------------------------------------------------------------------------------------------------------------------
# ------------------------------------------------------------------------------------------------------------------------------
# UY ISHI
# ------------------------------------------------------------------------------------------------------------------------------
# ------------------------------------------------------------------------------------------------------------------------------
# 1-topshiriq
from abc import ABC, abstractmethod

class transport(ABC):
    @abstractmethod
    def move(self):
        pass

class car(transport):
    def move(self):
        print("Mashina yurmoqda")

class bike(transport):
    def move(self):
        print("Motosikl yurmoqda")

t1 = car()
t2 = bike()
t1.move()
t2.move()
# ------------------------------------------------------------------------------------------------------------------------------
# 2-topshiriq
class Employee(ABC):
    @abstractmethod
    def get_salary(self, amount):
        pass

class FullTimeEmployee(Employee):
    def get_salary(self, amount):
        print(f"To'liq ish vaqti xodimi oyligi: {amount}")

class PartTimeEmployee(Employee):
    def get_salary(self, amount):
        print(f"Qisman ish vaqti xodimi oyligi: {amount}")

e1 = FullTimeEmployee()
e2 = PartTimeEmployee()
e1.get_salary(10000000)
e2.get_salary(70000000)
# ------------------------------------------------------------------------------------------------------------------------------
# 3-topshiriq

class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass

class EmailNotification(Notification):
    def send(self, message):
        print(f"Email orqali yuborildi: {message}")

class SMSNotification(Notification):
    def send(self, message):
        print(f"SMS orqali yuborildi: {message}")   

class TelegramNotification(Notification):
    def send(self, message):
        print(f"Telegram orqali yuborildi: {message}")

n1 = EmailNotification()
n2 = SMSNotification()
n3 = TelegramNotification()
n1.send("Salom, bu email xabari!")
n2.send("Salom, bu SMS xabari!")
n3.send("Salom, bu Telegram xabari!")
# ------------------------------------------------------------------------------------------------------------------------------
# 4-topshiriq

# ---
# ---
# ---