m = 15


def aa():
    global m
    m = 20


aa()

print(m)


old_list = [20, "python", True, 3.14, 15, 6]
new_list = [
    x for x in old_list if isinstance(x, (int, float)) and not isinstance(x, bool)
]
print(new_list)
big_list = sorted(new_list, reverse=True)
print(big_list)
little_list = sorted(new_list)
print(little_list)
new_list2 = [x * 2 for x in new_list]
print(new_list2)
old_list[1] = "我爱学python"
print(old_list)
old_list.append("AI")
print(old_list)
old_list.append(["你好", "aigc"])
print(old_list)
temp_list1 = old_list.copy()
index = temp_list1.index(True)
temp_list1.pop(index)
print(temp_list1)
temp_list2 = old_list.copy()
temp_list2.remove(True)
print(temp_list2)
temp_list3 = old_list.copy()
index = temp_list3.index(True)
del temp_list3[index]
print(temp_list3)
