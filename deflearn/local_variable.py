# 局部变量
# python中的变量，具有访问的权限，

sum = 5


def test():
    num = 10
    print(f"test中的num的值：{num}")
    global sum
    sum = 11 + num


print(f"调用test()方法前的值：{sum}")

test()

print(f"调用test()方法后的值：{sum}")
