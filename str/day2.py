# formt()
# 模版字符串，formt(值0.值1....)
a = "我叫{},今年{}岁了，身高{}米".format("小明", 18, 1.76)
print(a)


# format 用法 ：{<值序号>：<格式控制标记>}
words = "design"
words = "{:#<10}".format(words)
print(words)
print(len(words))

words = "design"
words = "{:@>10}".format(words)
print(words)
# ^ 居中对齐
words = "design"
words = "{:%^16}".format(words)
print(words)

words = 31415926
# 显示千位分隔符
print("{0:,}".format(words))
words = 3.1415926
print("{:.5f}".format(words))
words = "design"
print("{:.5}".format(words))

print("{:c}".format(97))
print("{:x}".format(12))
print("{:E}".format(126.3))
print("{:%}".format(0.56))


name = "小明"
age = 18
print(f"我叫{name},年龄{age}")


l = ".,.,.,.,..,,.,.,.,."
print(l)


# 字符串运算符
aa = "宝剑锋从磨砺出" + "，" + "梅花香自苦寒来"
print(aa)
print("加油!" * 3)
k = "a"
n = "b"
print(k > n)
print(k < n)
aa = "abcdefgDDDRDDRTD"
print(aa.upper())  # 大写
print(aa.lower())  # 小写
print(aa.capitalize())  # 首字母大写
print(aa.title())
print("全都转小写：%s" % aa.lower())
print("首字母大写{}".format(aa.capitalize()))
