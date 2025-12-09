# import turtle

# # 创建屏幕和海龟对象
# screen = turtle.Screen()
# screen.bgcolor("white")
# screen.title("卡通人物")

# pen = turtle.Turtle()
# pen.speed(5)
# pen.pensize(2)


# def draw_face():
#     """绘制脸部轮廓"""
#     pen.penup()
#     pen.goto(0, -100)
#     pen.pendown()
#     pen.fillcolor("peachpuff")  # 肤色
#     pen.begin_fill()
#     pen.circle(100)  # 绘制圆形脸部
#     pen.end_fill()


# def draw_eyes():
#     """绘制眼睛"""
#     # 左眼
#     pen.penup()
#     pen.goto(-35, 35)
#     pen.pendown()
#     pen.fillcolor("white")
#     pen.begin_fill()
#     pen.circle(15)  # 左眼白色部分
#     pen.end_fill()
#     pen.fillcolor("black")
#     pen.begin_fill()
#     pen.circle(5)  # 左眼瞳孔
#     pen.end_fill()

#     # 右眼
#     pen.penup()
#     pen.goto(35, 35)
#     pen.pendown()
#     pen.fillcolor("white")
#     pen.begin_fill()
#     pen.circle(15)  # 右眼白色部分
#     pen.end_fill()
#     pen.fillcolor("black")
#     pen.begin_fill()
#     pen.circle(5)  # 右眼瞳孔
#     pen.end_fill()


# def draw_mouth():
#     """绘制微笑的嘴巴"""
#     pen.penup()
#     pen.goto(-40, -20)
#     pen.pendown()
#     pen.setheading(-60)  # 设置方向
#     pen.circle(40, 120)  # 绘制微笑弧线


# # 执行绘制函数
# draw_face()
# draw_eyes()
# draw_mouth()

# # 完成绘制
# pen.hideturtle()
# screen.exitonclick()


from turtle import *

# 初始化设置
screensize(500, 500)
pensize(5)
home()
seth(0)
pd()
color("black")

# 【头部轮廓】通过一系列圆弧勾勒头部形状
circle(20, 80)  # 0
circle(200, 30)  # 1
circle(30, 60)  # 2
circle(200, 29.5)  # 3
circle(20, 60)  # 4
circle(-150, 22)  # 5
circle(-50, 10)  # 6
circle(50, 70)  # 7

# 记录鼻子位置，便于后续定位面部特征
x_nose = xcor()
y_nose = ycor()

circle(30, 62)  # 8
circle(200, 15)  # 9

# 【鼻子】
pu()
goto(x_nose, y_nose + 25)
seth(90)
pd()
begin_fill()
circle(8)
end_fill()

# 【眼睛】
pu()
goto(x_nose + 48, y_nose + 55)
seth(90)
pd()
begin_fill()
circle(8)
end_fill()

# 【耳朵】使用不同颜色和弧线表现耳朵的立体感
pu()
color("#444444")  # 使用深灰色
goto(x_nose + 100, y_nose + 110)
seth(182)
pd()
circle(15, 45)  # 1
color("black")
circle(10, 15)  # 2
circle(90, 70)  # 3
circle(25, 110)  # 4
rt(4)
circle(90, 70)  # 5
circle(10, 15)  # 6
color("#444444")
circle(15, 45)  # 7

# 【身体】
pu()
color("black")
goto(x_nose + 90, y_nose - 30)
seth(-130)
pd()
circle(250, 28)  # 1
circle(10, 140)  # 2
circle(-250, 25)  # 3
circle(-200, 25)  # 4
circle(-50, 85)  # 5
circle(8, 145)  # 6
circle(90, 45)  # 7
circle(550, 5)  # 8

# 【尾巴】
seth(0)
circle(60, 85)  # 1
circle(40, 65)  # 2
circle(40, 60)  # 3
lt(150)
circle(-40, 90)  # 4
circle(-25, 100)  # 5
lt(5)
fd(20)
circle(10, 60)  # 6

# 【背部】
rt(80)
circle(200, 35)

# 【项圈】
pensize(20)
color("#F03C3F")  # 红色项圈
lt(10)
circle(-200, 25)

# 【爱心铃铛】
pu()
fd(18)
lt(90)
fd(18)
pensize(6)
seth(35)
color("#FDAF17")  # 金色铃铛
begin_fill()
lt(135)
fd(6)
right(180)  # 画笔掉头
circle(6, -180)
backward(8)
right(90)
forward(6)
circle(-6, 180)
fd(15)
end_fill()

# 【前小腿】
pensize(5)
pu()
color("black")
goto(x_nose + 100, y_nose - 125)
pd()
seth(-50)
fd(25)
circle(10, 150)
fd(25)

# 【后小腿】
pensize(4)
pu()
goto(x_nose + 314, y_nose - 125)
pd()
seth(-95)
fd(25)
circle(-5, 150)
fd(2)

# 完成绘制
hideturtle()
done()
