# tell()方法
# 获取文件当前的读写位置，返回整数 整数以字节为单位
# 中文 UTF-8 一个中文占三个字节

file = open("fileleam/a.txt", encoding="utf-8")
locatino = file.tell()
print(locatino)
file.read(2)
locatino = file.tell()
print(f"读取2个字符后的位置：{locatino}")
file.read(2)
locatino = file.tell()
print(f"读取2个英文后的位置：{locatino}")
file.close()

# seek() 方法
# 控制文件的读写位置，实现文件的随机读写
# seek(offset,from) offset 偏移量 读写位置需要移动的字节数; from 起始位置 0 文件开头 1 当前位置 2 文件末尾
file = open("fileleam/a.txt", encoding="utf-8")
file.seek(6, 0)
readstr = file.read(2)
print(readstr)
file.close()

file = open("fileleam/c.txt", mode="rb")
file.seek(6, 0)
aa = file.read(2)
print(f"改为rb读取模式后,便宜6个字节后,读取的内容：{aa}")

locatino = file.seek(2, 1)
