# 异常
# zero 0
# 除数为0的错误
# ZeroDivisionError: division by zero
# print(1 / 0)

# NameError: name 'name' is not defined
# 变量名未定义的错误
# print(name)

# IndexErro
# 索引的错误
aa = [1, 2, 3, 4]
# IndexError: list index out of range
# print(aa[4])


# 属性错误
# AttributeError: 'Dog' object has no attribute 'name'
class Dog:
    pass


dog = Dog()
# print(dog.name)

# 文件未找到的错误
# FileNotFoundError: [Errno 2] No such file or directory: 'aa.text'
# file = open("aa.text")


# 捕获与处理异常
# try-except-else-finally
#
# try:
#   可能发生异常的代码块
# except [异常类 [as 变量名]]   ##FileNotFoundError as e
#   捕获异常后的处理代码块
# else:
#   没有发生异常的处理代码
# finally:
#   无论是否发生异常都执行的代码  #file.colse()
#


# 补货与处理异常
# try-except-else-finally
#
# try:
#    可能发生异常的代码块
# except [异常类[as 变量名]]   ##
# 捕获异常后的处理代码块
# else:
#    没有发生异常的代码
# finally:
#        无论是否发生异常都执行的代码  #file.colse()

# 1.捕获单个异常
num1 = int(input("输入被除数："))
num2 = int(input("输入除数："))
try:
    print(num1 / num2)
except ZeroDivisionError:
    print("除数为0，不对的！")

print("程序继续运行，真好！")


# 2.捕获多个异常
try:
    num1 = int(input("输入被除数："))
    num2 = int(input("输入除数："))
    print(num1 / num2)
except (ZeroDivisionError, ValueError) as e:

    print("出错了，原因：", e)
