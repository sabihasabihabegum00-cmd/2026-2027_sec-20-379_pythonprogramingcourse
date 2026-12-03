"""Example of operator overloading with the + operator."""


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        """Define how two Vector objects are added with +."""
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"


vector1 = Vector(2, 3)
vector2 = Vector(4, 1)
result = vector1 + vector2

print("First vector:", vector1)
print("Second vector:", vector2)
print("Sum:", result)
