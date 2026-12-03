"""Polymorphism using method overriding in Python."""


class Shape:
    def describe(self):
        print("This is a shape.")


class Circle(Shape):
    def describe(self):
        print("This is a circle.")


class Rectangle(Shape):
    def describe(self):
        print("This is a rectangle.")


def show_shape(shape):
    """The same method call works with different Shape objects."""
    shape.describe()


shapes = [Shape(), Circle(), Rectangle()]
for shape in shapes:
    show_shape(shape)
