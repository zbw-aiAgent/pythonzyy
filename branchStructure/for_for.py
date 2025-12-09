# list_info = ["小明", 18, 1.75, bool("人工智能")]

# for item in list_info:
#     print(f"列表中的元素：{item}")

# list_len = len(list_info)
# print(list_len)
# for i in range(0, list_len):
#     print(list_info[i])

# dict_info = {"name": "小明", "age": 18, "sg": 1.75, "ai": bool("人工智能")}
# for key, vlue in dict_info.items():
#     print(f"字典中的元素：建={key},值={vlue}")

# a = dict_info.get("name")
# print(a)


for i in range(1, 6):
    for j in range(0, i):
        print("*", end="")
    print()

for i in range(1, 10):
    for j in range(1, i + 1):
        print("%d * %d = %-2d " % (j, i, i * j), end="")
    print("")
