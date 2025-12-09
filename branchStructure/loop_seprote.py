# 循环控制
# 跳出循环控制的关键字 break
# 通过与if配合使用

# while 循环条件：
#    代码段1
#    if 判段条件：


num = int(input("请输入一个数字："))
fact = 1
i = 1
while i <= num:
    fact = fact * i
    i += 1
    if i == 4:
        break

print(f"num!={fact}")


# 循环控制
# 跳出循环控制的关键字 break
# 通过与if配合使用
# for 临时变量  in 目标可代送对象
#  代码段1
#  if 判断条件：
#     break
#  代码段2

str_1 = "好好好学习，天天向上"
for char in str_1:
    # print(f"前每一个字符是：{char}")
    if char == "，":
        break
    print(f"后每一个字符是：{char}")

# continue 系统关键字 不会是程序跳出整个循环，但会是程序跳出本次循环
# while  循环条件
#  代码段1
#  if 判断条件：
#     break
#  代码段2
str_1 = "好好好学习，天天向上"
for char in str_1:
    # print(f"前每一个字符是：{char}")
    if char == "，":
        pass
    else:
        print(f"后每一个字符是：{char}")


str_1 = "好好好学习，天天向上"
for char in str_1:
    # print(f"前每一个字符是：{char}")
    if char == "，":
        continue
print(f"后每一个字符是：{char}")
