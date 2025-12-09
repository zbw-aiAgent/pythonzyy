# 数据的维度 描述事物之间联系的概念数量。
# 一条线 只有长度 线就是一维事物
# 长方形 有长度和宽度 面积就是二维事物
# 长方体 有长度、宽度、高度、体积就是三维事物

# 1.基于维度的数据分类：一维数据、二维数据、三维数据、多维数据
# （1,2,4,5,6，） （a,2,true) [1,2,3,4]  都属于一维数据
# 2.数学中矩阵和二位数组属于二维数据
# python中嵌套列表、嵌套元组属于二维数据
# (1,2),(3,4)）属于二维数据
# 3.多维数据是具有多维的数据 python中的字典 属于多维数据。
# HTML (Hyper text Markup language) 超文本标记语言 网页
# JOSN (JavaScript object Notation)JS对象简谱 跨语言、跨平台的一中数据交换格式
# <XMl>

# 不同维度数据的存储与读写
# 数据存储到文件、数据库、网络中
# 二维数据大多存储在csv文件中

csv_file = open("fileleam/d.csv", encoding="gbk")

for line in csv_file:
    print(line)
