x = 5


def fur():
    global x
    x = 5
    print(x)
    return x


print(x)
fur()

set1 = {8, 66, 22, 77, 33, 11}
set1.add(1)
set1.add(2.8)
set1.add("你好")
set1.add(True)
set1.add(15)
set1.add(6)
set1.add(35)
print(set1)
set1.remove(True)
set1.discard("你好")
print(set1)
new_list = [x * 2 for x in set1]
print(new_list)
