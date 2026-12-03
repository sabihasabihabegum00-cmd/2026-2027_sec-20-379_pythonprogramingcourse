"""Example of a Python constructor using __init__."""


class Car:
    def __init__(self, make, model, year):
        """Initialize a new car object with its details."""
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print(f"{self.year} {self.make} {self.model}")


# __init__ runs automatically when each Car object is created.
car1 = Car("Toyota", "Corolla", 2022)
car2 = Car("Honda", "Civic", 2024)

car1.display_info()
car2.display_info()
