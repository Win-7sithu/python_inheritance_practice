
class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self._mileage = 0
    def start_engine(self):
        return f"{self.make} {self.model} engine started!"

    def drive(self, miles):
        self._mileage += miles
        return f"Drove {miles} miles. Totoal mileage: {self._mileage}"

    def __str__(self):
        return f"{self.year}, {self.make}, {self.model}"

v1 = Vehicle('japan', 'v24', 2001)
print(v1.start_engine())
print(v1.drive(6))
print(v1)

class Car(Vehicle):
    def __init__(self, make, model, year, doors):
        super().__init__(make, model, year)
        self.doors = doors

    def honk(self):
        return f"{self.model},{self.doors} Car makes sound 'Ponnk'(loud sound)."

car1 = Car('USA', 'A21', 2023, 4)
print(car1.start_engine())
print(car1.drive(10))
print(car1.honk())
print(car1)

class Motorcycle(Vehicle):
    def __init__(self, make, model, year, engine_size):
        super().__init__(make,model, year)
        self.engine_size = engine_size

    def wheelie(self):
        return f"{self.make},{self.engine_size} is luxury brand."

bike1 = Motorcycle('German', 'S1', 2024, '1000cc')
# print(bike1.start_engine())
# print(bike1.drive(20))
# print(bike1.wheelie())
# print(bike1)

c1 = Vehicle()