# 完整的Person类和Student类定义
class Person:
    def __init__(self, name, age, height):
        self.name = name
        self.age = age
        self.height = height
        self.__weight = 65  # 私有属性

    def study(self):
        print("学习")

    def getinfo(self):
        print(
            f"姓名：{self.name}，年龄：{self.age}，身高：{self.height}cm，体重：{self.__weight}kg"
        )

    def get_weight(self):
        return self.__weight

    def set_weight(self, weight):
        if weight > 0:
            self.__weight = weight
        else:
            print("体重必须为正数！")


class Student(Person):
    def __init__(self, name, age, height, student_id):
        super().__init__(name, age, height)
        self.student_id = student_id

    def study(self):
        print(f"学生{self.name}（学号：{self.student_id}）正在努力学习！")


# 使用示例
if __name__ == "__main__":
    # 创建学生对象（使用我的信息）
    me = Student("张三", 20, 175, "20230001")

    # 调用方法
    me.study()  # 输出学习信息
    me.getinfo()  # 输出完整信息

    # 修改并查看体重
    me.set_weight(70)
    print(f"更新后的体重：{me.get_weight()}公斤")
