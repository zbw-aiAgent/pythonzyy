# 方法： 实例方法、类方法、静态方法


class Car:
    color = "红色"
    wheels = 4

    def drive(self):
        print("行驶")

    def info(self):
        self.drive()
        self.color = "黑色"
        self.wheels = 6
        print(f"车的颜色是：{self.color},车子的轮子数是：{self.wheels}")
        self.drive()


car = Car()
car.drive()
car.info()


# 类方法
# classmethod
class TestCar:
    @classmethod
    def test(cls):  # class cls
        print("我是测试的类方法")
        print(f"测试汽车的轮子数：{cls.wheels}")
        cls.wheels = 4
        print(f"改装后的测试汽车的轮子数：{cls.wheels}")


# TestCar.test()  # 我是测试的类方法
testCar = TestCar()
# testCar.test()


# 静态方法
# static 静态
# @staticmethod
class BigCar:
    wheels = 4

    @staticmethod
    def test():
        print(f"大汽车的轮子数：{BigCar.wheels}")
        print("我是静态方法")

    def drive(self):
        print("慢慢行驶")


BigCar.test()
bigCar = BigCar()
bigCar.test()

# 私有方法
# __方法名


class prlvateCar:
    __wheels = 4

    def __test(self):
        print("我是定义的私有方法")

    def drive(self):
        print("行驶")
        self.__test()


littleCar = prlvateCar()
littleCar.drive()
# littleCar.__test()

# 构造方法  类中定义的特殊方法
# 用于在创建对象时对对象进行初始化操作。
# 任何类都有一个默认的构造方法。
# 如果定义类的时候，显式的定义了构造方法，Python会自动调用显示定义的构造方法。
# 无参构造 有参构造 (sel1除外)
# 构造方法的作用: 实例化对象时, 传递对象初始化的必要属性
# __init__


class CurCar:
    def __init__(self, color, wheels):
        self.color = color
        self.wheels = wheels

    def info(self):
        print(f"现代汽车的颜色是：{self.color},汽车的轮子数：{self.wheels}")


curCar = CurCar(color="白色", wheels=4)
curCar.info()
