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

# gf(foo) # 改变了原始函数的调用方式

def gf(func):
    start_time = time.time()
    return func # 这里确实不改变调用方式，但是提前return导致增加的功能失效，二者不能两全
    end_time = time.time()
    print(f"运行了{end_time - start_time}秒")

foo = gf(foo)

foo()




