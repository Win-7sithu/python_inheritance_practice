'''
class BasicBankAccount:
    def __init__(self, account_holder, initial_amount = 0):
        self.account_holder = account_holder
        self.__balance = initial_amount

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"Deposite {amount} to {self.__balance}."
        return f"Amount must be greater than 0!"

    def withdrawal(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            return f"Withdrawal {amount} from {self.__balance}"
        return f"Withdrawal Failure!"

    def get_balance(self):
        return self.__balance

account1 = BasicBankAccount('nca', 100)
print(account1.deposit(20))
print(account1.withdrawal(23))
print(account1.get_balance())
print(account1.account_holder)
# print(account1.__balance)
# print(account1._BasicBankAccount__balance)
print("=" * 50)

class ModernBankAccount:
    def __init__(self, account_holder, initial_amount = 0):
        self.account_holder = account_holder
        self._balance = initial_amount

    @property
    def balance(self):
        """Get the balance"""
        return self._balance
    @balance.setter
    def balance(self, amount):
        """Set the amount"""
        if amount < 0:
            raise ValueError("Balance cannot be negative!")
        self._balance = amount


    @property
    def balance_formatted(self):
        """Read only: the balance"""
        return f"{self._balance:,.2f}"

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount #Uses the setter
            return f"Deposited: ${amount}"
        return f"Deposit amount must be positive!"


account2 = ModernBankAccount('khaing', 1000)
print(account2.balance_formatted)
print(account2.deposit(500))
print(account2.balance)
print(account2.__dict__)

account2.balance = 2000
print(account2.balance_formatted)

try:
    account2.balance = -100
except ValueError as e:
    print(f"Error prevented: {e}")

print("=" * 50)

class Temperature:
    def __init__(self, celsius = 0):
        self._celsius = celsius

    @property
    def celsius(self):
        return self._celsius
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise f"Temperature can not be below absolute zero"
        self._celsius = value

    @property
    def fahrenheit(self):
        return (self._celsius * 9/5) + 32
    @fahrenheit.setter
    def fahrenheit(self, value):
        self._celsius = (value - 32) * 5/9

    @property
    def kelvin(self):
        return self._celsius + 273.15

    def __str__(self):
        return f"{self._celsius}°C = {self.fahrenheit}°F = {self.kelvin}"

temp = Temperature(25)
print(temp.celsius)
print(temp.fahrenheit)
print(temp.kelvin)
print(temp)

temp.fahrenheit = 95
print(f"Changes from fahrenheit; {temp}")
print(temp.celsius)
print(temp.kelvin)
print("=" * 50)
'''

class Person:
    def __init__(self, name, age):
        self._name = name
        self._age = age

    @property
    def name(self):
        return self._name
    @name.setter
    def name(self, value):
        if value == "":
            raise ValueError("Name can't be empty strings!")
        self._name = value

    @property
    def age(self):
        return self._age
    @age.setter
    def age(self, value):
        if value< 0 or value > 150:
            raise ValueError("Age must be between 0 and 150.")
        self._age = value

    def check_gender(self):
        male = "mku"
        if self.name[:1].lower() in male:
            return "he"
        else:
            return "she"

    def __repr__(self):
        return f"{self.name}, {self.age}"

    def __str__(self):
        return f"The name of this person is {self.name} and {self.check_gender()} is {self.age} years old."

    @property
    def is_adult(self):
        return self._age >= 18
        # if self._age >= 18:
        #     return True
        # else:
        #     return False

# Test your Person class:
person = Person("John", 25)
print(f"{person.name} is {person.age} years old")
print(f"Is adult: {person.is_adult}")
person.age = 17
print(f"Is adult: {person.is_adult}")
person.name = "David"
print(person)
print(person.__dict__)


print("=" * 50)
# print("=" * 50)
# print("Key Concepts:")
# print("• Private (__): Hard to access, name mangling")
# print("• Protected (_): Convention - don't access directly")
# print("• @property: Makes method look like attribute")
# print("• @setter: Controls how attribute is modified")
# print("• Read-only properties: Only define getter, no setter")