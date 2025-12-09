# python中扩展名为.py的文件就是模块
# 文件的名称就是模块的名称
# 使用import语句导入模块
# import 模块1 模块2
import time
import random  # 随机

print("aaaaaaa")
# time.sleep(2)
print("bbbbbb")

print(random.random())

print(random.random() * 10)

print(random.randint(2, 11))

# 使用from_import 语句导入模块
# from 模块名 import 变量，函数名  类名
from time import sleep

sleep(3)


def sleep(a):
    print(a)


sleep(3)

from time import *

print(2546)
sleep(2)
print(6666)

# from  从....里面  import 导入  sleep 睡眠    as 从命名
from time import sleep as sp

sp(2)


def sleep():
    pass
