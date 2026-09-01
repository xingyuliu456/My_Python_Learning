class Student:
    def __init__(self, name, age):
        print("Initializing Student object...")
        self.name = name
        self.age = age

    def __new__(cls, *args, **kwargs):
        print("Creating a new Student object...")
        # return super().__new__(cls)

# 如果不调用 super().__new__(cls)，则不会创建对象，__init__ 方法也不会被调用
stu = Student("Alice", 20)

try:
    print(stu.name)  # This will raise an AttributeError since the object was not created
except AttributeError as e:
    print(f"Error: {e}")
