# 字符串的查找与替换的方法
# 1.find()方法 查找 找到
# find(sud,start,end)  sud = 子串 start = 开始 end = 结束
words = "宝剑锋从磨砺出 ,梅花香自苦寒来"
# method 方法
result_one = words.find("从")
print(result_one)
result_two = words.find("自", 4, 6)
print(result_two)
print(words.find("梅花香自苦寒来"))
print(words.find("来"))


# replace()方法  替换
# replace(old,new,count)
words = "宝剑锋从磨砺出 ,梅花香自苦寒来 宝剑锋从磨砺出 ,梅花香自苦寒来"
ff = words.replace("梅花", "树叶")
print(ff)
words = "宝剑锋从磨砺出 ,梅花香自苦寒来 宝剑锋从磨砺出 ,梅花香自苦寒来 宝剑锋从磨砺出 ,梅花香自苦寒来"
pp = words.replace("梅花香自苦寒来", "太阳下山", 2)
print(pp)
words = "宝剑锋从磨砺出 ,梅花香自苦寒来 宝剑锋从磨砺出 ,梅花香自苦寒来 宝剑锋从磨砺出 ,梅花香自苦寒来"
kk = words.replace("磨砺出", "内心来", 2)
print(kk)


#######分割字符串######
# splip()分割
# split(sep,masplit)  sep = 分隔符  默认分隔符是空格 masplit最大分割数
words = "宝剑 锋从 磨砺出 ,梅花 香自 苦寒来"
dd = words.split()
print(words)
print(dd)
print(len(dd))
print(list(words))
xx = words.split(",")
print(xx)
print(len(xx))
