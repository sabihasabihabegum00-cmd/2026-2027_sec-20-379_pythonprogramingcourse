"""Examples of multiple and multilevel inheritance in Python."""


# Multiple inheritance: one class inherits from two parent classes.
class Flyer:
    def fly(self):
        print("Flying through the sky.")


class Swimmer:
    def swim(self):
        print("Swimming in the water.")


class Duck(Flyer, Swimmer):
    def quack(self):
        print("Quack!")


print("Multiple inheritance:")
duck = Duck()
duck.fly()
duck.swim()
duck.quack()


# Multilevel inheritance: a class inherits from a derived class.
class Animal:
    def eat(self):
        print("The animal is eating.")


class Mammal(Animal):
    def walk(self):
        print("The mammal is walking.")


class Dog(Mammal):
    def bark(self):
        print("Woof!")


print("\nMultilevel inheritance:")
dog = Dog()
dog.eat()   # Inherited from Animal
dog.walk()
dog.bark()
