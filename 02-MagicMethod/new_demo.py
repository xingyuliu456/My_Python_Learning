# class Student:
#     def __init__(self, name, age):
#         print("Initializing Student object...")
#         self.name = name
#         self.age = age

#     def __new__(cls, *args, **kwargs):
#         print("Creating a new Student object...")
#         return super().__new__(cls)

# # 如果不调用 super().__new__(cls)，则不会创建对象，__init__ 方法也不会被调用
# stu = Student("Alice", 20)

# 继承不可变的类
# class MyInt(int):
#     def __new__(cls, value):
#         print("Creating a new MyInt object...")
#         return super().__new__(cls, abs(value))

# # 创建 MyInt 对象
# num = MyInt(-3.45)
# print(num)

# 实现单例模式
class Student:
    _instance = None

    def __new__(cls, name, age):
        if cls._instance is None:
            print("Creating a new Student object...")
            cls._instance = super().__new__(cls)
        else:
            print("Returning existing Student object...")
        return cls._instance

    def __init__(self, name, age):
        self.name = name
        self.age = age
        
# 创建 Student 对象
stu1 = Student("Alice", 20)
stu2 = Student("Bob", 22)
# 这里打印的是同一个地址
print(stu1)
print(stu2)