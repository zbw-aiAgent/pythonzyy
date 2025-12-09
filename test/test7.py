test = "黄河之水天上来"
print(test[0:4])
print(test[3:5])
print(test[-4:-2])
print(test[-4:5])
print(test[::3])
print(test[-2:])
print(test[5:])


my_list = [44, "dd", bool(00), 1.25]
my_list.remove(bool(00))
print(my_list)
my_list.insert(1, 22)
print(my_list)
my_list.append(33)
print(my_list)
my_list.remove(1.25)
print(my_list)
my_list.remove("dd")
print(my_list)
k = [11, 16]
my_list.extend(k)
print(my_list)
my_list.sort()
print(my_list)
my_list.reverse()
print(my_list)
# 我叫{}，学的是{}，今年是{}年，赚了{}元 学会了

name = input("请输入你的名字：")
class_name = input("请输入你学的专业")
year = int(input("请输入年份"))
money = int(input("今年赚的钱数"))
soft_name = input("学习的编程语言")

print(
    "我叫%s,  学的是%s,今年是%d年,赚了%.2f元, 学会了%s"
    % ("小明", "人工智能", 2005, 55.3555, "python"),
)


print(
    f"我叫{name},  学的是{class_name},今年是{year }年,赚了{money}元, 学会了{soft_name }"
)
print(
    "我叫{},  学的是{},今年是{}年,赚了{}元, 学会了{}".format(
        name, class_name, year, soft_name
    )
)
