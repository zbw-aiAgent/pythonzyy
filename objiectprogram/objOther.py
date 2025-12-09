# 1.重写父类方法


class Person:
    def say_hello(self):
        print("hi hello!")


class Chineseperson(Person):
    def say_hello(self):
        print("你好")


cPerson = Chineseperson()
cPerson.say_hello()


# super() 函数
#  如果在子类重写了父类的方法了，还想调用父类的方法，就需要使用super()函数，去调用父类的方法。


class Car:
    def drive(self):
        print("启动后，慢慢开始行驶")


class CurCar(Car):
    def drive(self):
        super().drive()
        print("开始飞速行驶")


curCar = CurCar()
curCar.drive()


# 多态 面向对象的重要特征之一
# 让不同类的同一功能可以通过同一个接


class Cat:
    # 代码解释|函数注释|调优建议|行间注释|生成单测
    def cry(self):
        print("喵喵叫")


class Dog:
    # 代码解释|函数注释|调优建议|行间注释|生成单测
    def cry(self):
        print("汪汪叫")


def animal_cry(obj):
    obj.cry()


cat = Cat()
dog = Dog()
animal_cry(cat)
animal_cry(dog)
