# 库（library）
# python库中提供大量的函数和方法
# 两种种类型：标准库 （standard library） 和 第三方库 （Third Party library ）
# 标准库：random, time ,tutle , os，sys,math
# 第三方库:jieba、wordcloud
# 随机数工具：Randow库
import random

print(random.random())
print(random.randint(1, 10))
print(random.uniform(2, 6))
print(random.choice([1, 3, 5]))
print(random.choice((1, 5, 22, 27)))
print(random.randrange(1, 10, 3))
a = [1, 3, 5, 7, 9, 11]
random.shuffle(a)
print(a)

b = random.sample(a, 4)
print(b)


# 日期时间工具类：time库
import time

# time()函数
# 从世界标准时间1970年1月1日0时0分0秒到现在的总秒数
print(time.time())
# 1秒=1000毫秒=1000000微秒
# 1s=1000s=1000000us


print(time.localtime())
print(time.gmtime())
# 重点   时分秒
print(time.strftime("%Y-%m-%d %H--%M--%S"))
print(time.strftime("%H:%M:%S"))

as_time = time.asctime()
print(as_time)  # Wed Nov 19 15:24:22 2025

print(time.ctime())  # Wed Nov 19 15:24:22 2025
print(time.ctime(36.36))
