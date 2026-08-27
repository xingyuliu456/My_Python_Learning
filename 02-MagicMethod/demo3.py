class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} is {self.age} years old."

    def __repr__(self):
        return f"Student(name={self.name!r}, age={self.age!r})"

stu = Student("Alice", 20)
print(stu)  # Calls __str__
print(str(stu))  # Calls __str__
print(stu.__str__())  # Calls __str__ (not recommended to call directly)
print("--------------")

print([stu])  # Calls __repr__ for list representation
print(repr(stu))  # Calls __repr__
print(stu.__repr__())  # Calls __repr__ (not recommended to call directly)