# 写文件
# write(str) 向文件中写入数据

# file = open("fileleam/a.txt", "+a", encoding="utf-8")

# file.write("我的头发是真发")


file = open("fileleam/c.txt", encoding="utf-8")
line1 = file.readline()
print(line1)
file.close()

file = open("fileleam/c.txt", "+a", encoding="utf-8")

file.write("5.aigc")
file.close()

file = open("fileleam/c.txt ", encoding="utf-8")

line1 = file.readline()
print(line1)
line2 = file.readline()
print(line2)
line3 = file.readline()
print(line3)
file.close()


file = open("fileleam/c.txt", encoding="utf-8")
result = file.readlines()
print(result)
for line in result:
    print(f"每一行的内容：：：：{line}")
file.close()
