# ——all——
# 加减乘除
# python为模块定义的重要的一下划线


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b > 0:
        return a / b
    else:
        print("除数不能为零")
