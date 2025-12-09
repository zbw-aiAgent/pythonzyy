a = ("hujhih", 2, 2.3, bool(2))
s = ["gyuhgg", 3, 3.2, bool(2)]
s.append("你好")
print(s)
s.insert(2, "python")
print(s)
s.pop()
print(s)


c = [10, 7, 22]
# s += c
# print(s)
s.extend(c)
print(s)
# s.sort()
print(s)
b = [1, 1.1, 10, 7, 22]
b.sort()
print(b)
b.reverse()
print(b)
b.clear()
print(b)
aa = "精诚所至，金石为开"
# aa = list(aa)
print(len(aa))
print(aa)
print(aa[2])
print(aa[2:7])
print(aa[::3])
# print("我叫%s,今年%d岁了" % ("小明,18"))
j = {"name": "小明", "age": "20"}
print(j)
name = "小明"
age = 22
print(f"我叫{name},今年{age}岁了")
nn = "小张"
kk = 15
sg = 1.66
print(f"我叫{nn}，今年{kk},身高{sg}")
pp = "赵四"
mm = "小晶"
bb = 1.75
oo = 40
print(f"我叫{pp},今年{oo}岁了,爱好{mm},身高{bb}")
