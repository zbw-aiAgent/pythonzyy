# 封装
# （1）定义私有属性
# （2）添加两个供外界调用的公共方法，分别用于设置或获取私有属性值。


class Person:
    def __init__(self, name):
        self.name = name
        self._age = 0

    def git_age(self):
        return self._age

    def set_age(self, newAge):
        self._age = newAge


littlePerson = Person("小明")
littlePerson.set_age(16)
print(f"小人的年龄:{littlePerson.git_age()}")

# 继承描述的是类与类之间的关系
# 通过继承，一个类可以从另一个类获取公有属性和公有方法，并且子类可以扩展功能（属性，方法）

# 单继承
# 子类只继承一个父类
# 猫  --> 波斯猫，折耳猫，追尾猫


class Cat(object):
    def __init__(self, color):
        self.colr = color

    def cry(self):
        print("喵喵叫")

    def __eye(self):
        print("阴阳眼")


class ZeCat(Cat):
    def ze(self):
        print("折耳猫的特殊特征：折耳")

    def __specialwb(self):
        print("折耳猫，带有特殊的黑尾尖")

    def gelSpecail(self):
        self.__specialwb()


zeCat = ZeCat("黑白")
zeCat.cry()
zeCat.colr = "纯黑白色"
print(f"折耳猫的颜色：{zeCat.colr}")
zeCat.ze()

zeCat.gelSpecail()

cc = Cat("灰色")


# 多继承
# class 子类名 （父类1，父类2，...）
class House:
    def live(self):
        print("供人居住")


class Car:
    def drive(self):
        print("行驶")


class HouseCar(House, Car):
    pass


houseCar = HouseCar()
houseCar.live()
houseCar.drive()
