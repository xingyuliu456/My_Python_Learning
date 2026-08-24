# def hahaha():
#     print("hahaha")

# a = hahaha

# a()

# 高阶函数

import time
def foo():
    time.sleep(3)
    print("in foo")

# def gf(func):
#     start_time = time.time()
#     func()
#     end_time = time.time()
#     print(f"运行了{end_time - start_time}秒")

# gf(foo)

# def gf(func):
#     start_time = time.time()
#     func()
#     end_time = time.time()
#     print(f"运行了{end_time - start_time}秒")
#     return func

# foo = gf(foo)

# foo()

import time

def gf(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        res = func(*args, **kwargs)  # 只有在调用 foo() 时才会运行到这里
        end_time = time.time()
        print(f"运行了{end_time - start_time}秒")
        return res
    return wrapper  # 返回函数对象本身，不要加括号 ()

@gf  # 等价于 foo = gf(foo)
def foo():
    time.sleep(3)
    print("in foo")

foo()  # 此时只会执行一次并完成计时

