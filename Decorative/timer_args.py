# import time

# def timer(func):
#     def gf(name):
#         start_time = time.time()
#         func(name)
#         end_time = time.time()
#         print('运行时间为：', end_time - start_time)
#     return gf # 返回嵌套函数地址

# @timer # 相当于foo = timer(foo)
# def foo(name):
#     time.sleep(3)
#     print("in foo", name)

# foo('hehe')

import time

def timer(func):
    def gf(*args, **kwargs): # 通过提供不定量的参数，来适应不同的函数
        start_time = time.time()
        func(*args, **kwargs)
        print(args, kwargs)
        end_time = time.time()
        print('运行时间为：', end_time - start_time)
    return gf # 返回嵌套函数地址

@timer # 相当于foo = timer(foo)
def foo(name, age):
    time.sleep(3)
    print("in foo")
    print("name:", name)
    print("age:", age)

foo('hehe', 12)