
class Dog:
    def __init__(self, name, age, color):
        self.name = name
        self.age = age
        self.color = color

    def display(self):
        return f"Name: {self.name},\nAge: {self.age},\nColor: {self.color}"

    def speak(self):
        return f"{self.name} says 'WOOF!'."


class Puppy(Dog):
    def __init__(self,name, age, color):
        super().__init__(name, age, color)

    def speak(self):
        return f"{self.name} speaks 'Wooff'(with a small voice)"


dog_1 = Dog('Blackie', 4, 'brown')
print(dog_1.display())
print(dog_1.speak())

dog_2 = Puppy('Whity', 1, 'black')
print(dog_2.display())
print(dog_2.speak())
