a = []
print(a, type(a))


f = [5, 7, 6, 4, 2]
f[2] = 9
print(f)
f[3] = 3
print(f)


j = [5, 6, 7]
j += f
print(j)
# len元素个数
print(len(j))
# min()最小  max()最大
print(min(j))
print(max(j))
# 追加
j.append(44)
print(j)
# 列表是可以迭代，extend追加 等于+=
k = [6, 6]
j.extend(k)
print(j)
# insrt 插入
j.insert(2, 666)
print(j)
j.insert(0, 888)
print(j)
# pop删除指定坐标 元素
j.pop(0)
print(j)
# remove 移除 指定元素
j.remove(6)
print(j)
# reverse是反转
j.reverse()
print(j)
# clear 清空
# j.clear()
# print(j)
# sort排序
j.sort()
print(j)
j.insert(5, 999)
print(j)
aa = ["破", "釜", "沉", "舟"]
for a in aa:
    print(a)
