# import time

# def foo():
#     time.sleep(3)
#     print("in foo")

# def timer(func):
#     def gf():
#         start_time = time.time()
#         func()
#         end_time = time.time()
#         print('运行时间为：', end_time - start_time)
#     return gf

# foo = timer(foo)
# foo()

import time

def timer(func):
    def gf():
        start_time = time.time()
        func()
        end_time = time.time()
        print('运行时间为：', end_time - start_time)
    return gf # 返回嵌套函数地址

@timer # 相当于foo = timer(foo)
def foo():
    time.sleep(3)
    print("in foo")

foo()
