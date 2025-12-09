# turtle 小海龟的意思 python中的标准库，用于绘制图行，比如线，园
import turtle as tt

# setup生成一个画布 canvas
tt.setup(800, 600)

# 创建画笔 pen
# 设置画笔的尺寸
tt.pensize(5)
# 设置画笔移动速度 取值范围是1-10
tt.speed(1)
# 设置画笔颜色
# 1.用英文单词字符串的形式设置颜色 red, green,blue,yellow,black,white
# 2.用RGB三原色设置颜色  R：0-255 G：0-255 B：0-255 （255,255,255）<0,0,0> (125,125,125)
# 3.十六进制  #000000 #FFFFFF #FF0000 #00FF #0000FF #ab00de
tt.color("red")

# tt.penup()  # 抬起画笔
# tt.pendown()  # 放下画笔

# tt.forward(100)  # 前进100个单位
# tt.backward(50)  # 向后50个单位
# tt.goto(100, 100)  # goto(x,y) 移动坐标(x,y)

# tt.right(45)  # 右转45度
# tt.left(90)  # 左转90度
# tt.seth(90)  # 向某个方向旋转

tt.forward(200)
tt.right(90)
tt.forward(200)
tt.right(90)
tt.forward(200)
tt.right(90)
tt.forward(200)

tt.fillcolor("orange")
tt.begin_fill()
tt.circle(100)
tt.end_fill()


tt.done()  # 创建画布结果
