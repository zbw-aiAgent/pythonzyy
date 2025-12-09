# while循环嵌套 while循环中使用while循环
# while 循环条件：
#   代码段1：
#  while 循环条件2：
#   代码段2：

i = 1

while i < 6:
    j = 0
    while j < i:
        print("*", end="")
        j += 1
    print()
    i += 1


i = 1

while i <= 9:
    j = 1
    while j <= i:
        print(f"{j}*{i}={i*j}", end="\t")
        j += 1
    print()
    i += 1
