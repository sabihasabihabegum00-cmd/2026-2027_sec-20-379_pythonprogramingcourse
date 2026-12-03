"""Example of method overriding in Python."""


class Animal:
    def speak(self):
        print("The animal makes a sound.")


class Cat(Animal):
    def speak(self):
        """Override the parent method with cat-specific behavior."""
        print("The cat says: Meow!")


class Dog(Animal):
    def speak(self):
        """Override the method and then call the parent implementation."""
        super().speak()
        print("The dog says: Woof!")


animal = Animal()
cat = Cat()
dog = Dog()

animal.speak()
cat.speak()
dog.speak()
