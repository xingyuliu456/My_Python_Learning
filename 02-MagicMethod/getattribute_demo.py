class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __getattribute__(self, item):
        try:
            print("getattribute方法被调用，属性：", item)
            return super().__getattribute__(item)
        except AttributeError as e:
            print(e)
            print("访问了未定义属性", item)

stu = Student("zhangsan", 18)
print(stu.name)
print('---------------')
print(stu.xxx)
