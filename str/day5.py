# join()方法
# 链接  连接
# 能连接对象有  字符串  元组  列表  集合  字典
a = "真好玩"
b = "python"
c = a.join(b)
print(c)
c = "，".join(["今天天气很好", "适合出去玩", "可以打篮球", "可以跑步"])
aa = ("11", "66", "100")
bb = ",".join(aa)
print(bb)
aa = {"1.23", "2.35", "hello", "******"}
bb = "--".join(aa)
print(bb)
print(type(bb))
cc = bb.split("--")
print(cc)
dd = set(cc)
print(dd)
ee = {"name": "名字", "age": "18", "gendar": "男"}
ff = "$".join(ee)
print(ff)
