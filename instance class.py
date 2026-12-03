"""Examples of instance, class, and static methods in Python."""


class Student:
    school_name = "Green Valley School"
    student_count = 0

    def __init__(self, name, grade):
        self.name = name
        self.grade = grade
        Student.student_count += 1

    def introduce(self):
        """Instance method: uses data from this student object."""
        print(f"I am {self.name}, in grade {self.grade}.")

    @classmethod
    def show_school(cls):
        """Class method: uses data shared by the whole class."""
        print(f"School: {cls.school_name} (students created: {cls.student_count})")

    @staticmethod
    def is_valid_grade(grade):
        """Static method: checks a value without using object or class data."""
        return isinstance(grade, int) and 1 <= grade <= 12


student = Student("Mina", 8)

student.introduce()
Student.show_school()
print("Is grade 8 valid?", Student.is_valid_grade(8))
