"""A simple example of a class and objects in Python."""


class Student:
    """Represents a student with a name and age."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, I am {self.name} and I am {self.age} years old.")


# Create two objects (instances) from the Student class.
student1 = Student("Asha", 15)
student2 = Student("Ravi", 16)

# Use each object's method.
student1.introduce()
student2.introduce()
