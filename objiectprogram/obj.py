# python是面向对象的编程语言。 java js
# 面向过程的编程语言。 c
# python的源码是完全基于面向对象的思想设计的。

# 1.什么是面向对像？
# 面向过程只考虑函数中封装的逻辑代码，而不考虑函数的归属关系。
# 面向对象关注的不是解决问题的过程，而是解决问题的对象。

# 五子棋 面向过程执行顺序
# 1.开始游戏
# 2.绘制棋盘初始画面
# 3.落黑子
# 4.绘制棋盘落黑子画面。
# 5.判断黑色方是否有输赢。如果有，则结束游戏，否则继续游戏。
# 6.落白子
# 7.绘制棋盘落白子画面。
# 8.判断白色方是否有输赢。如果有，则结束游戏，否则继续游戏。

# 五子棋 面向对象执行顺序
# 1. 玩家：执黑、白子双方，负责决定落子的位置。
# 2. 棋盘：负责绘制当前游戏的画面，向玩家反馈棋盘的状况。
# 3. 规则系统：负责判断游戏的输赢，决定游戏是继续还是结束。

# 面向对象的特性：封装、继承、多态
# 1.封装:把数据(属性)和相关的操作(方法)封装成一个独立的对象,以实现对数据的保护。
# 2.继承:子类持有父类已有的属性和方法,可以直接使用。增强代码的复用性,提高开发效率。
# 3. 多态：同一个属性或者方法在父类和子类中具有不同的实现方式。

# 类与对象
# 类：描述一类事物的抽象，是具体事物特征的抽象。
# 对象：类的具体实例，是具体事物的具体表现（属性，方法）。

# 类的定义
# 在python中定义类使用关键字keyword       类 class   self 自己
# class 类名：
#       属性 = 属性值
#       def 方法名（self，  参数1，参数2 ....）
#       方法体


# 定义一个汽车类
class Car:
    wheels = 4

    def drive(self):
        print("行驶")


# 对象的创建与使用
# 创建对象的语法格式：
# 变量名 = 类名（）
car = Car()
# 对象创建好了，接着去访问对象中的属性和方法
# 对象名.属性名
# 对象名.方法名（参数1，参数2....）
# print(f"汽车的轮子个数：{car.wheels}")
# car.drive()

# 属性： 类属性 和 实例属性
litterCar = Car()
print(f"汽车的轮子个数：{litterCar.wheels}")
print(f"没改汽车的轮子个数：{Car.wheels}")

# 修改类的属性
xmCar = Car()
Car.wheels = 6
print(f"小米汽车的轮子：{xmCar.wheels}")
print(f"当前的修改后汽车图纸的轮子：{Car.wheels}")

xmCar.wheels = 8
print(f"小米汽车改动轮子数后的轮子个数：{xmCar.wheels}")
print(f"修改了小米汽车轮子后，汽车图纸的轮子数：{Car.wheels}")


# 2.实例属性
# 通过 self.属性名 = 属性值  1.定义在类构造方法 2.定义在其他的实例方法


class BigCar:
    color = "黑色"

    def drive(self):
        self.wheels = 8


bigCar = BigCar()
# bigCar.drive()
# print(f"一.大卡车的轮子数:{bigCar.wheels}")
bigCar.drive()
print(f"二.大卡车的轮子数:{bigCar.wheels}")
# print(f"三.大卡车图纸的轮子数:{BigCar.wheels}")

# 修改实例属性
bigCar2 = BigCar()
bigCar2.drive()
print(f"第二辆大卡车的轮子数：{bigCar2.wheels}")
bigCar2.wheels = 10
print(f"魔改后的第二辆大卡车的轮子数：{bigCar2.wheels}")

# 动态添加实例属性
bigCar3 = BigCar()
bigCar3.drive()
bigCar3.color = "红色"
print(f"第三辆大卡车的颜色：{bigCar3.color}")
bigCar4 = BigCar()
print(f"第四辆大卡车的颜色：{bigCar4.color}")
