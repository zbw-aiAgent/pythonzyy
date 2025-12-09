# 字符串的查找与替换的方法
# 1.find()方法 查找 找到
# find(sud,start,end)  sud = 子串 start = 开始 end = 结束
words = "人生得意须尽欢，莫使金樽空对月"
# method 方法
result_one = words.find("得")
print(result_one)
result_two = words.find("尽", 4, 6)
print(result_two)
print(words.find(" 莫使金樽空对月"))
print(words.find("使"))


# replace()方法  替换
# replace(old,new,count)
words = "人生得意须尽欢，莫使金樽空对月 "
ff = words.replace(" 金樽", "黄河 ")
print(ff)
words = "人生得意须尽欢，莫使金樽空对月 ，人生得意须尽欢，莫使金樽空对月 "
pp = words.replace("莫使金樽空对月 ", "太阳下山去唱歌", 1)
print(pp)
words = "人生得意须尽欢，莫使金樽空对月 "
kk = words.replace("意须尽欢 ", "内心来", 2)
print(kk)
words = "天生我材必有用，千金散尽还复来"
uu = words.replace("还复来", "就完蛋了")
print(uu)


#######分割字符串######
# splip()分割
# split(sep,masplit)  sep = 分隔符  默认分隔符是空格 masplit最大分割数
words = " 人生得意须尽欢，莫使金樽空对月 "
dd = words.split()
print(words)
print(dd)
print(len(dd))
print(list(words))
xx = words.split("@")
print(xx)
print(len(xx))
