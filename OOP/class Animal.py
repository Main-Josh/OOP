class Animal:
    def move(self):
        pass

class Dog(Animal):
    def move(self):
        print("Running 🐕")

class Bird(Animal):
    def move(self):
        print("Flying 🦅")

class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Bicycle(Vehicle):
    def move(self):
        print("Pedaling 🚲")

class Aircraft:
    def move(self):
        pass

class Plane(Aircraft):
    def move(self):
        print("Flying ✈️")

class Chopper(Aircraft):
    def move(self):
        print("Hovering 🚁")


objects = [Dog(), Bird(), Car(), Bicycle(), Plane(), Chopper()]

for obj in objects:
    obj.move()
