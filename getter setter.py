"""Example of getter and setter methods in Python."""


class Student:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    def get_age(self):
        """Getter: return the student's age."""
        return self._age

    def set_age(self, age):
        """Setter: update the age only if the value is valid."""
        if not isinstance(age, int) or age < 0:
            raise ValueError("Age must be a non-negative whole number.")
        self._age = age


student = Student("Mina", 15)
print("Age:", student.get_age())

student.set_age(16)
print("Updated age:", student.get_age())
