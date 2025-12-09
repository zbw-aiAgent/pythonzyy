dic_name = {}
b = [1, 2, 3, 4, 5, 6]
del b[0]
print(b)
info = ["汉族", "爱好篮球", "群众"]
a = {"name": "小明", "age": "18", "length": 1.85, "islernpython": True, "info": info}
print(a)
name = a["name"]
print(name)
a["name"] = "小海"
print(a)
a["tc"] = "跑步"
print(a)

b = a.keys()
print(b)
c = a.values()
print(c)
d = a.items()
print(d)
e = a.get("info")
print(e)
print(a.get("aaa"))
e = a.get("aaa", "小赵")
print(e)
a.update({"name": "小李", "tc": "跳绳", "haircolor": "blue"})
print(a)
del a["age"]
print(a)
print(len(a))
de = a.pop("nmen", "你删除的这个元素没有")
print(de)
print(a)
a.popitem()
print(a)

print("name" in a)
print("name" not in a)
for key, value in a.items():
    print(f"建：{key}  值：{value}")
