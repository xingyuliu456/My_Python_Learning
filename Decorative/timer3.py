# import time
#
# def timer(unit):
#     def outer(func):
#         def inner(*args, **kwargs): # 通过提供不定量的参数，来适应不同的函数
#             start_time = time.time()
#             func(*args, **kwargs)
#             print(args, kwargs)
#             end_time = time.time()
#             if unit == 'minutes':
#                 print('运行时间为：', (end_time - start_time) / 60, '分钟')
#             elif unit == 'seconds':
#                 print('运行时间为：', end_time - start_time, '秒')
#         return inner # 返回嵌套函数地址
#     return outer
#
# @timer('minutes') # 相当于foo = timer('minutes')(foo),涉及两次赋值，最后一定是inner
# def foo(name, age):
#     time.sleep(3)
#     print("in foo", name, age)
#
# foo('hehe', 12) # 相当于inner('hehe', 12)

import time

def timer(unit):
    def outer(func):
        def inner(*args, **kwargs): # 通过提供不定量的参数，来适应不同的函数
            start_time = time.time()
            result = func(*args, **kwargs)
            print(args, kwargs)
            end_time = time.time()
            if unit == 'minutes':
                print('运行时间为：', (end_time - start_time) / 60, '分钟')
            elif unit == 'seconds':
                print('运行时间为：', end_time - start_time, '秒')
            return result # 返回原始函数的返回值
        return inner # 返回嵌套函数地址
    return outer

@timer('minutes') # 相当于foo = timer('minutes')(foo),涉及两次赋值，最后一定是inner
def foo(name, age):
    time.sleep(3)
    print("in foo", name, age)
    return name

print(foo('hehe', 12)) # 相当于inner('hehe', 12)