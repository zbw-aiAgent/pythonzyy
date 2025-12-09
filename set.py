# 集合中的元素是唯一的，互不相同
create_list = {10, 3.1415, "python", bool(0)}
print(create_list)
str_1 = "学习python"
ste_name = set(str_1)
print(ste_name)
tup = (1, 2, 3, "你好", "你好", 3)
print(tup)
set2 = set(tup)
print(set2)
set3 = {1, 2, 3, "你好"}
print(set3)
set4 = set()
a = 12
a = (5, 3, 5, 5)
set4.add(a)
set4.add(5)
set4.add("ddddd")
set4.add(True)
set4.add(1.333)
print(set4)
b = set4.pop()
print(b)
print(set4)
set4.clear()
print(set4)

A = {1, 2, 3, 4, 5}
B = {5, 87, 9, 10, 11}
C = A.intersection(B)
print(f"集合c = {C}")
set6 = A.copy()
print(A)
print(set6)
A.update({5, 87, 9})
print(A)
A.difference_update(B)
print(A)
C = A.union(B)
print(C)
C = A.difference(B)
print(C)


set_one = set("waht")
set_two = set("hat")
print(f"set_one集合:{set_one}  ==== set_two集合: {set_two}")
b = set_one < set_two
print(b)
b = set_one > set_two
print(b)
