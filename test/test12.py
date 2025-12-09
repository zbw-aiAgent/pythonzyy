ls = [1, 2, 3, 4, 5, 6, 7, 8]

for i in ls:
    print(i)

new_ls = [i * i for i in ls]
print(new_ls)

new_ls2 = [temp * temp for temp in ls if temp * temp > 4]
print(new_ls2)

# 带 if-else语句的列表推导式
new_ls3 = [temp if temp % 2 == 0 else temp * 2 for temp in ls]
print(new_ls3)


str_1 = "我们一起学习人工智能，pyhon是基础"
str_2 = "(1,2,3,4)"
tt = tuple(str_2)
print(tuple(tt))
