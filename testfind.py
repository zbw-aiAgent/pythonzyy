# 字符串的查找与替换的方法
# 1.find()方法 查找 找到
# find(sud,start,end)  sud = 子串 start = 开始 end = 结束
words = "烹羊宰牛且为乐，会须一饮三百杯"
# method 方法
result_one = words.find("三")
print(result_one)
result_two = words.find("乐", 4, 8)
print(result_two)
print(words.find("会须一饮三百杯"))
print(words.find("牛"))
nn = words.find("乐")
nn = words.find("宰", 1, 6)


# replace()方法  替换
# replace(old,new,count)
words = " 烹羊宰牛且为乐，会须一饮三百杯"
yy = words.replace("为乐", "吃喝")
print(yy)
words = " 烹羊宰牛且为乐，会须一饮三百杯, 烹羊宰牛且为乐，会须一饮三百杯,烹羊宰牛且为乐，会须一饮三百杯"
gg = words.replace(" 会须一饮三百杯,", " 吃喝玩乐", 2)
print(gg)
words = " 烹羊宰牛且为乐，会须一饮三百杯, 烹羊宰牛且为乐，会须一饮三百杯,烹羊宰牛且为乐，会须一饮三百杯"
kk = words.replace(" 烹羊", "杀鸡", 1)
print(kk)


#######分割字符串######
# splip()分割
# split(sep,masplit)  sep = 分隔符  默认分隔符是空格 masplit最大分割数
words = " 烹羊 宰牛 且为乐，会须 一饮 三百杯"
vv = words.split()
print(words)
print(vv)
print(len(vv))
print(list(words))
cc = words.split("%")
print(cc)
print(len(cc))
