# class A:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
# class B(A):
#     def __init__(self, name, age):
#         # self.age = age
#         super().__init__(name, age)
#
# n1 = B('apple', 5)
# print(B.__mro__)
#
# print(n1.age)
# print(n1.name)

'''

class Cpu:
    def __init__(self, model, storage):
        self.model = model
        self.storage = storage
        print(self.model, self.storage)

class Monitor:
    def __init__(self, size, quality):
        self.size = size
        self.quality = quality
        print(self.size, self.quality)

class Computer(Cpu, Monitor):
    def __init__(self, model, storage,size, quality):
        Cpu.__init__(self,model, storage)
        Monitor.__init__(self, size, quality)
        print("Computer class finished.")

c1 = Computer(2021, 500, 14, 'FHD')


class Car:
    def __init__(self,brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display(self):
        return f"{self.brand}\n{self.model}\n{self.year} Display method"

    def __str__(self):
        return f"{self.brand}\n{self.model}\n{self.year} Magic Strings"

car_1 = Car('Toyota', 'V1', 2008)
car_2 = Car('BMW', 'S3', 2012)

print(car_1.display())
print(car_2.display())
print(car_1)

class BankAccount:
    def __init__(self,owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount < 0:
            return "Deposit Error!"
        self.balance += amount
        #return f"Deposit amount = {amount}, new_balance = {self.balance}"

    def withdraw(self, amount):
        if amount > self.balance:
            return "Withdraw amount Error!"
        self.balance -= amount
        #return f"Withdraw amount =  {amount}, new_balance = {self.balance}"

    def check_balance(self):
        return f"{self.balance:,.2f}"

b1 = BankAccount('nca', 1000)
b1.deposit(120)
b1.check_balance()
b1.withdraw(91.5)
print(b1.check_balance())

print(b1.deposit(1))
print(b1.withdraw(0.0001))
print(b1.check_balance())


class BankAccount:
    def __init__(self,owner, balance):
        self.owner = owner
        self.__balance = balance

    @property
    def balance(self):
        return f"{self.__balance:,.2f}"

    # @balance.setter
    # def balance(self, amount):
    #     self.__balance = amount

    # @balance.getter
    # def balance(self):
    #     return f"{self.__balance:,.2f}"

    def deposit(self, amount):
        if amount < 0:
            return "Deposit Error! Deposit amount can't be less than zero!"
        self.__balance += amount
        return f"Successful, new balance = {self.__balance}"

    def withdraw(self, amount):
        if amount > self.__balance:
            return "Withdrawal Error! Insufficient funds."
        if amount < 0:
            return "Amount must be positive."
        self.__balance -= amount
        return f"Withdraw successful ${amount}, new balance = {self.__balance}"



b1 = BankAccount('wst', 100)
print(b1.balance)
# b1.balance = 20
# print(b1.balance)
print(b1.withdraw(30.2))
print(b1.balance)
print(b1.deposit(1100))
print(b1.balance)
print(b1.withdraw(2000))
print(b1.balance)
'''

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} is {self.age} years old."

class Student(Person):
    def __init__(self,name, age, student_id):
        self.student_id = student_id
        super().__init__(name, age)

    def __str__(self):
        return f"{self.name}, {self.age}, {self.student_id}"

    def study(self):
        return f"{self.name} is studying."

st_1 = Student("mg mg", 14, '001')
print(st_1.study())
print(st_1)


