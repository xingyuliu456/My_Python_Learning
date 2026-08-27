class Student:
    def __init__(self, name, age):
        print("Initializing Student object...")
        self.name = name
        self.age = age

stu = Student("Alice", 20)
print(stu)  # Calls __str__ method
print(stu.__str__())  # Calls __str__ method (not recommended to call directly)
print(repr(stu))  # Calls __repr__ method
print(stu.__repr__())  # Calls __repr__ method (not recommended to call directly)
# 以上无法定制打印信息