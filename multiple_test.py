'''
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
print("=" * 50)

from codecs import namereplace_errors


# class exmaple_function:
#     def __init__(self, *args, **kwargs):
#         print(f"args: positional arguments {args}")
#         print(f"kwargs: keywords arguments {kwargs}")
#
# print("===Positional arguments and Keyword Arguments===")
# fun_1 = exmaple_function(1,2,3, 'apple', name = 'thae', age = 28, location = 'yangon')
#
# print('\n' + "=" * 50)

# class RegularClass:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         print(f"Regular Class __init__{name} {age}  called ")

# r1 = RegularClass('khaing', 25)
# print(r1.__dict__)
#
# class BadMixin:
#     def __init__(self):
#         from datetime import datetime
#         self.created_time = datetime.now()
#         print("BadMixin __init__ called.")
#
# try:
#     class BrokenClass(BadMixin, RegularClass):
#         def __init__(self, name, age):
#             BadMixin.__init__(self)
#             RegularClass.__init__(self,name, age)
#     test = BrokenClass('test', 34)
# except Exception as e:
#     print(f"Problem with BadMixin approach: {type(e).__name__}")
#
# test1 = BrokenClass('Test2', 2008)
# print(test1.__dict__)

import time
class RegularClass:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print(f"Regular Class Called____ {name}, {age}")
        time.sleep(1)

class GoodMixin:
    def __init__(self, *args, **kwargs):
        print(f"GoodMixin Started:===> {args}, {kwargs}")
        time.sleep(1)
        from datetime import datetime
        self.created_time = datetime.now()
        print(self.created_time)
        super().__init__(*args, **kwargs) #This will call the next class if there is a class behind it.
        print("End of GoodMixin👋👋👋")
        time.sleep(1)

class WorkClass(GoodMixin, RegularClass):
    def __init__(self, name, age):
        print(f"WorkClass Started: {name}, {age}")
        time.sleep(1)
        super().__init__(name,age)#This will call the GoodMixin, the first parent class, first order in MRO.
        print("WorkClass Ended!!!👉👉👉")
        time.sleep(1)


w1 = WorkClass('thae', 26)
# print(w1.created_time)
# print(WorkClass.__mro__)
'''

class Parent:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print("Parent", name)
        super().__init__()

class Mixin:
    def __init__(self, *args, **kwargs):
        print("Mixin start.")
        print(args, kwargs)
        super().__init__(*args, **kwargs)
        print("Mixin ended.")

class Child(Mixin, Parent):
    def __init__(self, name, age):
        print("Child Class Start.")
        self.age = age
        super().__init__(name, age)
        print("Child class Ended.")

c1 = Child('baby', 4)
print(Child.__mro__)


