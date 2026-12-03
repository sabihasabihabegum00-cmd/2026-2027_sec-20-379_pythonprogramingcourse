"""Abstraction in Python using ABC and abstract methods."""

from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        """Each concrete shape must provide its own area calculation."""
        pass

    def describe(self):
        print(f"Area: {self.area():.2f}")


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2


shapes = [Rectangle(4, 5), Circle(3)]
for shape in shapes:
    shape.describe()

# Shape() cannot be created directly because it has an abstract method.
