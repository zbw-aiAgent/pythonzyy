# 多分支结构
# if_elif_elst
# if 判断条件1：
#   代码段1
# elif 判断条件2：
#   代码段2
# else:
#   代码段3
# day = input("请输入一个（1~7）之间的数字")
# if day in "12345":
#     print(f"今天是星期{day},属于工作日")
# elif day in "67":
#     print(f"今天是星期{day},属于周末，非工作日")
# else:
#     print(f"{day}你输入的不属于1-7之间的数字")

# input函数接收输入
# score = int(input("请输入一个分数"))
# if score <= 60:
#     print(f"你的分数是{score},不及格")
# elif score > 60 and score <= 70:
#     print(f"你的分数是{score},及格")
# elif 70 < score <= 80:
#     print(f"你的分数是{score},好")
# elif 80 < score <= 90:
#     print(f"你的分数是{score},优秀")
# elif 90 < score <= 100:
#     print(f"你的分数是{score},完美")
# else:
#     print("你输入的分数不行")


# 分支
# if 判断条件1：
#    代码段1
#    if 判断条件2：
#   代码段2
# ----
# day = input("请输入一个（1~7）之间的数字")
# if day in "1234567":
#     if day in "12345":
#         print(f"今天是星期{day},属于工作日")
#     elif day in "67":
#         print(f"今天是星期{day},属于周末，非工作日")
# else:
#     print("你输入的不对")


zuoye = int(input("请输入一个分数"))
if 0 <= zuoye <= 60:
    if 0 < zuoye < 60:
        print(f"你的分数是{zuoye},不及格")
        if 0 < zuoye <= 30:
            print(f"你的分数是{zuoye},再来一年")
elif 30 <= zuoye <= 60:
    print(f"你的分数是{zuoye},补考")
    if 30 <= zuoye <= 40:
        print(f"你的分数是{zuoye},叫家长")
elif 60 <= zuoye <= 70:
    print(f"你的分数是{zuoye},及格")
    if 60 <= zuoye <= 65:
        print(f"你的分数是{zuoye},再写一张试卷")
    if 65 <= zuoye <= 70:
        print(f"你的分数是{zuoye},再抄一遍卷子")
elif 70 <= zuoye <= 80:
    print(f"你的分数是{zuoye},c级别")
elif 80 <= zuoye <= 90:
    print(f"你的分数是{zuoye},b级别")
elif 90 <= zuoye <= 99:
    print(f"你的分数是{zuoye},A级别")
elif 100 <= zuoye <= 100:
    print("你的分数是满分")

else:
    print("你输入的不对")
