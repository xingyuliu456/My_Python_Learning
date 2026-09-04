class Student:
    address = "China"
    def __init__(self, name, age):
        self.name = name
        self.__age = age

stu = Student("zhhangsan", 18)

# print(stu.__age)

print(dir(stu))
print(stu._Student__age)

print(dir(Student))

print(stu.__dict__)
print(Student.__dict__)
# 可用于动态改变对象的属性（注意不是类属性），只改变某个类实例的属性
stu2 = Student("lisi", 19)

stu.__dict__["gender"] = "male"
print(stu.gender)
print(stu2.gender) # 报错