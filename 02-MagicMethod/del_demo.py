class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.f = open('open.txt', 'w')  # Open the file in write mode

    def __repr__(self):
        return f"Student(name={self.name!r}, age={self.age!r})"
        
    def __del__(self):
        print(f"Deleting Student object: {self.name}")
        self.f.close()  # Close the file when the object is deleted

stu = Student("Alice", 20)
del stu
print("--------------")

# stu = Student("Alice", 20)
# a = stu
# del stu  # 这里不会删除，因为还有变量a指向它
# print("--------------")