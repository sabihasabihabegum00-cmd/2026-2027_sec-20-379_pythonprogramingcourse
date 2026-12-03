"""Example of single inheritance in Python."""


class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")


class Dog(Animal):
    """Dog inherits the name and eat() method from Animal."""

    def bark(self):
        print(f"{self.name} says: Woof!")


my_dog = Dog("Buddy")
my_dog.eat()   # Inherited from Animal
my_dog.bark()  # Defined in Dog
