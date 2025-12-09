class Person:
    def run(self):
        print("正在跑步")

    @classmethod
    def look(cls):
        print("正在观看")

    @staticmethod
    def say():
        print("正在说话")


p = Person()
p.run()
Person.look()
Person.say()


class Student:

    def __init__(self, work, learn):
        self.work = work
        self.learn = learn


s = Student(work="兼职编程", learn="Python课程")

print(f"工作：{s.work}，学习：{s.learn}")


#  定义父类 Dog（包含叫声、毛色属性）
class Dog:
    def __init__(self, bark_sound, fur_color):
        self.bark_sound = bark_sound
        self.fur_color = fur_color


#  定义子类（继承 Dog），并打印父类属性
class Puppy(Dog):
    def __init__(self, bark_sound, fur_color, age):
        super().__init__(bark_sound, fur_color)
        self.__age = age

    # 打印父类属性的方法
    def print_parent_attr(self):
        print(f"父类属性 - 叫声：{self.bark_sound}，毛色：{self.fur_color}")

    # get 方法：获取私有属性
    def get_age(self):
        return self.__age

    # 打印私有属性的方法
    def print_private_attr(self):
        print(f"子类私有属性 - 年龄：{self.__age}")


if __name__ == "__main__":
    # 实例化子类（传入父类属性和子类私有属性）
    puppy = Puppy(bark_sound="汪汪叫", fur_color="金黄色", age=2)

    # 打印父类属性
    puppy.print_parent_attr()  # 输出：父类属性 - 叫声：汪汪叫，毛色：金黄色

    # 打印子类私有属性（初始值）
    puppy.print_private_attr()  # 输出：子类私有属性 - 年龄：2


#  定义鱼类父类 Fish
class Fish:
    # 父类方法：吃浮游生物
    def eat(self):
        print("吃浮游生物")


# 鲸鱼子类 JFish（继承 Fish）
class JFish(Fish):
    # 鲸鱼的游泳方法
    def swim(self):
        print("游泳很壮观")

    # 重写父类 eat 方法：既保留父类行为，又添加自己的特性
    def eat(self):
        # 调用父类的 eat 方法（吃浮游生物）
        super().eat()
        # 新增自己的 eating 行为（一口吞大量鱼虾）
        print("一口吞大量鱼虾")


# 旗鱼子类 QFish（继承 Fish）
class QFish(Fish):
    # 旗鱼的游泳方法
    def swim(self):
        print("游泳非常快")


# 定义通用方法：接收鱼类对象为参数，调用其 swim 方法
def call_swim(fish):
    # 调用传入鱼类的游泳方法
    fish.swim()


whale = JFish()
sailfish = QFish()
print("鲸鱼的行为：")
whale.eat()
whale.swim()

print("\n旗鱼的行为：")
sailfish.eat()
sailfish.swim()


print("\n通过通用方法调用游泳：")
call_swim(whale)
call_swim(sailfish)
