# 系统内置函数   输出print()  输入input() type()
# <class "int">
# int() float() bool() str() list() tuple() dict() set()
# id()
# len() 获取复杂数据类型长度

# 1.提高代码的可读性和可维护性。 将功能封装成函数， 可以试戴吗更加模块化，易于理解和修改
# 2.减少带

# 注释：这个函数模块的功能
# def 函数名 (参数列表)：
#    函数体
#    return 语句

# 1.关键字def, 标志着函数的开始。
# 2.函数名：函数的唯一标识， 命名的方式遵循变量的命名规则
# 3.参数列表，可以有多个，也可以是一个，多个参数的时候用英文，隔开。根据参数的有无，可以分为有参函数和无参函数。
# 4.冒号：用于记函数体的开始
# 5.注释：尽量写清楚函数的功能注释。
# 6.函数体：函数每次调用时执行的代码，有一行或者多行语句构成。
# 7.return语句：标志着函数的返回值，没有return函数会结束，但是遇到return必定结束。


# b = 1


# def type_transform():
#     a = set(b)
#     print(type(a))
#     a = a + ","
#     a = a.split(",")
#     print(type(a))
#     return a


# type_transform()


# 获取数字的绝对值
# def get_num_absolute(x):
#     if x >= 0:
#         print(x)
#     else:
#         print(-x)


# get_num_absolute(-10)


# def input(lits):
#     num_1 = set(lits)
#     length = len(num_1)
#     if length > 10:
#         print(num_1 + "####")
#     elif 5 < length <= 10:
#         print(num_1[:3] + "@@@" + num_1[4:])
#     else:
#         print("!!!" + num_1)


# input("12345678")


# 1.程序在函数调用处暂停往下执行


def get_num_usl(x):
    """ "循环实现阶乘"""
    result = 1
    for i in range(1, x + 1):
        result *= i
    return result


for i in range(5, 11):
    print(f"{i}={get_num_usl(i)}")
