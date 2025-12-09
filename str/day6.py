# a = "破釜沉舟"
# s = "不行学习"
# d = a.join(s)
# print(d)
# aa = ("1.2", "1.3", "1.4", "1.5")
# c = "*****"
# f = c.join(aa)
# print(f)
# bb = f.split(c)
# print(bb)
# print(tuple(bb))
# dd = {"12", "13", "14", "16"}
# dd = c.join(dd)
# print(dd)
# dd = dd.split(c)
# print(dd)
# dd = set(dd)
# print(tuple(dd)), "********"
# print(dd)
# ee = {"namg": "名字", "age": "18", "endar": "男"}
# ee = c.join(ee)
# print(ee)
# ee = ee.split(a)
# print(ee)


print("我叫%s,年龄%d岁了,身高%.3f米" % ("小明", 18, 1.8))
name = input("请输入你的名字：")
age = int(input("请输入你的年龄："))
length = float(input("请输入你的身高："))
aa = {"name ": name, "age": age, "length ": length}
print("我叫%(name)s,年龄%(age)d岁了,身高%(length).2f" % aa)
print("我叫{},年龄%{}岁了,身高%{}米".format(name, age, length))
print(f"我叫{name},年龄%{age}岁了,身高{length}米")
text = "我叫" + name + "，年龄" + dd + "岁了，身高" + str(length) + "米"  # 第五种
print(text)
