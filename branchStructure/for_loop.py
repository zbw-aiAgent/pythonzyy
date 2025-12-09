#  遍历循环 ： for语句
# for语句用于实现遍历循环。遍历循环是指在循环中完成对目标对象的遍历
# 其中遍历是指逐个访问目标对象中的数据。
# 例如：逐个访问字符串中的每一个字符。

# for 临时变量  in 目标对象
#  代码段

str_1 = "学习python"
for char in str_1:
    print(char)

# 字符串 复杂类型：  元组  列表  集合  字典
str_5 = (1, 2.2, "12")
for itm in str_5:
    print(itm)

dict_1 = {"name": "xm", "age": 20}
for key, value in dict_1.items():
    print(f"字典中key:{key}===  字典中的value:{value}")

# range() 函数  生成一个可选带对象。 可选代的对象是连续的 或 有规律的整数
for i in range(9):
    print(i)

for i in range(2, 9):
    print(i)
for i in range(3, 9, 3):
    print(i)

str_2 = "python"
for i in range(len(str_2)):
    print(str_2[i])
