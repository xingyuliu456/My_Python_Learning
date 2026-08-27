class Student:
    def __init__(self, name, age):
        print("Initializing Student object...")
        self.name = name
        self.age = age

    def __str__(self):
        return f"Student(name={self.name}, age={self.age})"

    def __repr__(self):
        return f"Student(name={self.name!r}, age={self.age!r})"

stu = Student("Alice", 20)
print(stu)  # Calls __str__