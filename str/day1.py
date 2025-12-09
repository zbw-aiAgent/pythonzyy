print("444")
# 文本类型的数据
# 字符串时有序的字符集合 python字符的默认编码是 unicode utf-8 GBK GB2312 ASCII ISO-8859
# python双引号 ""  单引号''  三引号''' '''  """ """
a = "破釜沉舟"
c = """Let's learn pthon"""
c = "Let's learn pthon"

c = r"D:\2345\2345PIC\Hdpi"
c = r"D:\2345\next\aa"
# 转义字符 \n换行 \r回车符 \b退格符 \t水平制表符 \'单引号字符\"双引号字符
c = "ffffff\rfffff"


c = 'aaaaaa"a"aaaaaa'
print(c)


str_demo = "好点学习每天向上"
char0 = str_demo[-4]
print(char0)
# 字符串【起始索引：结束索引：步长】
print(str_demo[:2])
print(str_demo[5:])
print(str_demo[3:7])
print(str_demo[::3])
print(str_demo[::1])
str_demo = "好点学习,每天向上"
print(str_demo[::3])
print(str_demo[-8:-4])
print(str_demo[-4:6])
print(str_demo[2:7:2])
print(str_demo[:4] + str_demo[5:1])
#########字符串格式化#####
# S-->字符串   d-->整数  f-->浮点
print("我叫%s" % "小明")
