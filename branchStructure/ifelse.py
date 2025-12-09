# 判断条件
# 判断条件的值  True Falas
print(True)
print(False)
print(bool(1))
print(bool(0.0))
print(bool(" "))
print(bool(""))
print(bool("python"))
print(1 > 2)
print(2 in (1, 4, 55))
print(True not in [1, bool(""), 1.52])
print(1 > 2 & bool(0) == False)
# python中if语句构造 单分支结构 格式：
# if 判断条件：
#   代码段
str_1 = "abcd"
if "a" in str_1:
    print(f"字符a在{str_1}中")

# python中双分支结构： if-else语句
# if 判断条件
#   代码段1
# else
#   代码段2

day = input("请输入一个数值，要在（1~7）")
if day in "12345":  # 如果
    print(f"今天是工作日，是星期{day}")
else:
    print("今天是非工作日")
