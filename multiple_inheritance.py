'''
class Flyable:
    def __init__(self):
        self.can_fly = True

    def fly(self):
        return "Can fly high up "

    def land(self):
        return f"Land safely."

class Swimmable:
    def __init__(self):
        self.can_swim = True

    def swim(self):
        return "Swimming in the water."

    def dive(self):
        return "Can dive deeply."

class Duck(Flyable, Swimmable):
    def __init__(self, name):
        Flyable.__init__(self)
        Swimmable.__init__(self)
        self.name = name

    def quack(self):
        return f"{self.name} says Quack!!"

d1 = Duck('white')
print(d1.can_fly)
print(d1.fly())
print(d1.land())

print(d1.can_swim)
print(d1.swim())
print(d1.dive())

print(d1.quack())
print("="*50)

#MRO

class A:
    def method(self):
        return "Method from A"

class B(A):
    def method(self):
        return "Method from B"

class C(A):
    def method(self):
        return "Method from C"

class D(B, A):
    pass

d = D()
print(f"Calling from D: {d.method()}")

print("=" * 50)

class Vehicle:
    def __init__(self, brand):
        self.brand = brand
        print(f"Vehicle.__init__ called with{brand}")

    def start(self):
        return f"{self.brand} Vehicle starting."


class Electric:
    def __init__(self, battery_capacity):
        self.battery_capacity =  battery_capacity
        print(f"Electric.__init__ called with {battery_capacity}kWh.")

    def charge(self):
        return f"Charging {self.battery_capacity}kWh battery."

class Autonomous:
    def __init__(self, ai_level):
        self.ai_level = ai_level
        print(f"Auotonomous.__init__called with {ai_level}")

    def autopilot(self):
        return f"AI Level {self.ai_level} driving."


class TeslaCar(Vehicle, Electric, Autonomous):
    def __init__(self, brand, battery_capacity, ai_level, model):
        Vehicle.__init__(self,brand)
        Electric.__init__(self, battery_capacity)
        Autonomous.__init__(self, ai_level)
        self.modal = model

    def info(self):
        return f"{self.start()} - {self.charge()} - {self.autopilot()}"

t1 = TeslaCar('Tesla', 100, 5, 'Modal S')
print(t1.start())
print(t1.charge())
print(t1.autopilot())
print(t1.info())

print('= ' * 50)

class TimeStampMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from datetime import datetime
        self.created_time = datetime.now()

    def age_in_seconds(self):
        from datetime import datetime
        return (datetime.now() - self.created_time).total_seconds()


class LoggingMixin:
    def log(self, message):
        return f"[{self.__class__.__name__}] {message}"


class User(TimeStampMixin, LoggingMixin):
    def __init__(self, username, email):
        super().__init__()
        self.username = username
        self.password = email
        self.log(f"User {username} created.")

    def login(self):
        self.log(f"User {self.username} logged in.")
        return f"Welcome, {self.username}"

import time
user1 = User('alice', 'alice@gmail.com')
time.sleep(1)
print(f"User {user1.username} created {user1.age_in_seconds():,.2f} seconds ago.")
print(user1.login())
print('= ' * 50)

class Communication:
    def __init__(self):
        self.can_call = True
        self.can_text = True

    def make_call(self, number):
        return f"Calling {number} ............"

    def send_text(self, number, message):
        return f"Sending {message} to {number}."


class Camera:
    def __init__(self, megapixels):
        self.megapixels = megapixels

    def take_photo(self):
        return f"Taking {self.megapixels}Mp photo."

    def make_video(self):
        return f"Recording {self.megapixels}Mp video."


class GPS:
    def __init__(self):
        self.enable_gps = True

    def get_location(self):
        return "Current location: 40.7128° N, 74.0060° W"

    def navigate_to(self, destination):
        return f"Navigating to {destination}"


class SmartPhone(Communication, Camera, GPS):
    def __init__(self, brand, model, megapixels):
        Communication.__init__(self)
        Camera.__init__(self, megapixels)
        GPS.__init__(self)
        self.brand = brand
        self.model = model
        self.megapixels = megapixels

    def phone_info(self):
        return f"{self.brand} - {self.model} _ {self.megapixels} MP"

 # Test your SmartPhone class:
phone = SmartPhone("Apple", "iPhone 15", 48)
print(phone.phone_info())
print(phone.make_call("555-1234"))
print(phone.take_photo())
print(phone.get_location())


class Animal:
    def __init__(self, name):
        print(f"Animal.__init__called {name}")
        self.name = name


class Dog(Animal):
    def __init__(self, name, breed):
        print(f"Dog.__init__called {breed}")
        super().__init__(name)
        self.breed = breed

print("Single parent, child")
d1 = Dog('Buddy', 'Golden Retirever')
print(f"Dog MRO: {Dog.__mro__}")
print()

# Multiple Inheritance: super() follows Method Resolution Order (MRO)
class A:
    def __init__(self):
        print("A.__init__ called")

class B:
    def __init__(self):
        print("B.__init__ called")
        super().__init__()  # What does this call?

class C:
    def __init__(self):
        print("C.__init__ called")
        super().__init__()  # What does this call?

class D(B, C, A):
    def __init__(self):
        print("D.__init__ called")
        super().__init__()  # What does this call?

print("=== Multiple Inheritance - MRO determines the path ===")
print(f"D's MRO: {D.__mro__}")
print("When D calls super().__init__():")
d = D()
print()
print(f"B's MRO: {B.__mro__}")
print(f"C's MRO: {C.__mro__}")
print(f"A's MRO: {A.__mro__}")


class A:
    def __init__(self):
        print("A.__init__ called")

class B(A):
    def __init__(self):
        print("B.__init__called.")
        super().__init__()

class C(B, A):
    def  __init__(self):
        print("C.__init__called.")
        super().__init__()


print(C.__mro__)
c = C()


class A:
    def __init__(self):
        print("A.__init__")
        super().__init__()

class B(A):
    def __init__(self):
        print("B.__init__")
        super().__init__()

class C(A):
    def __init__(self):
        print("C.__init__")
        super().__init__()

class D(B,C):
    def __init__(self):
        print("D.__init__")
        super().__init__()

print(D.__mro__)
d = D()
'''

class MixingExample:
    def __init__(self, *args, **kwargs):
        print(f"Mixing __ini__ args = {args}, kwargs = {kwargs}")
        print(f"Mixing called __ I don't know what will come next.")
        super().__init__(*args, **kwargs)
        print("Mixing Example Finished.")

class BaseClass:
    def __init__(self, name, age):
        print(f"Calling BaseClas __init__ {name} {age}")
        self.name = name
        self.age = age
        print("Base Class finished.")

class CombineClass(MixingExample, BaseClass):
    def __init__(self, name, age):
        print(f"Combine Class __init__ starting {name}, {age} .")
        super().__init__(name, age)
        print("Combine Class finished!")

print(CombineClass.__mro__)
c1 = CombineClass('khaing', 24)