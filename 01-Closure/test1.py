# func_list = []
# for i in range(3):
#     def myfunc(x):
#         return x + i
#     func_list.append(myfunc)
#
# for f in func_list:
#     print(f(1))

# def deco(i):
#     def myfunc(x):
#         return x + i

#     return myfunc

# func_list = []
# for i in range(3):
#     func_list.append(deco(i))

# for f in func_list:
#     print(f(1))

def deco(i, j):
    print(f"i: {i}, j: {j}")
    def myfunc(x):
        return x + i

    return myfunc

func_list = []
for i, j in [(1, 2), (3, 4), (5, 6)]:
    func_list.append(deco(i, j))

for f in func_list:
    print(f(1))