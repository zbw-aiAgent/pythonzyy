# 变量的命名规则
# 1.纯英文
student = "张三"
# 2.纯大写
STUDENT = "李四"
# 3.首字母大写
Student = "王五"
# 4.英文+数字
student2 = "赵"
# 5.英文+下划线
student_123 = "李"

student_name = "钱6"
student_age = 15
studentAge = 16

# print(student)
# print(STUDENT)
# print(Student)
# print(student2)
# print(student_123)
# print(student_name)
# print(student_age)
# print(studentAge)

# 错误的命名
# 数字开头是错误 2student = ""
# 命名中间有特殊符号 studn$
# 系统关键字命名是错误 比如 if  else elif  False True is in for and as or with from help pass

# help 是系统关键字，是帮助的意思 下面这行代码就是输出pass这个关键字的意思
help("pass")
pass  # 占位符


# 计算1-n的和
n = int(input("请输入一个正整数："))
sum_n = 0
for i in range(1, n + 1):  # 1-n
    sum_n += i
    print("1~%d 的和为%d" % (n, sum_n))

    # 九九乘法表
    for i in range(1, 10):
        for j in range(1, i + 1):
            print("%d * %d = %-2d " % (j, i, i * j), end="")
        print("")


def age(n):
    if n == 1:
        c = 10
    else:
        c = age(n - 1) + 2
    return c


print(age(5))


h = (6, 666, 5, 3, 3.2, "python", bool(11), bool(""))
print(h)
a = (
    2,
    3,
    3645,
    bool("复合肥"),
    2,
)
a = 544
j = (2, 5, 346, 45)
print(a)
