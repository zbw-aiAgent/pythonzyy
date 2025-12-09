import turtle
import math
import time

# --- 数据准备 ---
# 为了让每个节气更有特色，我们可以为它们分配不同的主题色
colors = [
    "#8ECAE6",
    "#219EBC",
    "#023E8A",
    "#0077B6",
    "#023E8A",  # 春
    "#FFB703",
    "#FB8500",
    "#E63946",
    "#F72585",
    "#7209B7",  # 夏
    "#560BAD",
    "#4361EE",
    "#3A0CA3",
    "#3F37C9",
    "#4895EF",  # 秋
    "#560BAD",
    "#F72585",
    "#B5179E",
    "#4CC9F0",
    "#4895EF",  # 冬
    "#560BAD",
    "#4895EF",
]

solar_terms_24 = []
names = [
    "雨水",
    "惊蛰",
    "春分",
    "清明",
    "谷雨",
    "立夏",
    "小满",
    "芒种",
    "夏至",
    "小暑",
    "大暑",
    "立秋",
    "处暑",
    "白露",
    "秋分",
    "寒露",
    "霜降",
    "立冬",
    "小雪",
    "大雪",
    "冬至",
    "小寒",
    "大寒",
    "立春",
]
en_names = [
    "Rain Water",
    "Awakening of Insects",
    "Spring Equinox",
    "Pure Brightness",
    "Grain Rain",
    "Beginning of Summer",
    "Grain Buds",
    "Grain in Ear",
    "Summer Solstice",
    "Minor Heat",
    "Major Heat",
    "Beginning of Autumn",
    "End of Heat",
    "White Dew",
    "Autumn Equinox",
    "Cold Dew",
    "Frost's Descent",
    "Beginning of Winter",
    "Minor Snow",
    "Major Snow",
    "Winter Solstice",
    "Minor Cold",
    "Major Cold",
    "Beginning of Spring",
]
poems = [
    "随风潜入夜 润物细无声",
    "春雷响 万物长",
    "春风如贵客 一到便繁华",
    "清明时节雨纷纷",
    "风吹雨洗一城花",
    "天地始交 万物并秀",
    "物至于此 小得盈满",
    "家家麦饭美 处处菱歌长",
    "绿筠尚含粉 圆荷始散芳",
    "荷风送香气 竹露滴清响",
    "桂轮开子夜 萤火照空时",
    "天阶夜色凉如水 坐看牵牛织女星",
    "春种一粒粟 秋收万颗子",
    "露从今夜白 月是故乡明",
    "晴空一鹤排云上",
    "千家风扫叶 万里雁随阳",
    "霜叶红于二月花",
    "寒夜客来茶当酒",
    "雪粉华 舞梨花",
    "大雪满弓刀",
    "冬至大如年",
    "凌寒独自开",
    "燕山雪花大如席",
    "万紫千红总是春",
]

# 初始化节气数据
for i in range(24):
    solar_terms_24.append(
        {
            "name": names[i],
            "en_name": en_names[i],
            "poem": poems[i],
            "color": colors[i % len(colors)],  # 循环使用颜色列表
        }
    )

# --- 绘图设置 ---
screen = turtle.Screen()
screen.title("24节气 - 翻页展示")
screen.setup(800, 800)
screen.bgcolor("black")

# 创建画笔
pen = turtle.Turtle()
pen.speed(0)  # 设置为最快绘制速度
pen.hideturtle()  # 隐藏画笔箭头


# --- 核心绘制函数 ---
def draw_term_page(term_data):
    """
    绘制单个节气的完整页面。
    """
    # 1. 清空画布，为绘制新页面做准备
    pen.clear()

    # 2. 设置画笔颜色
    pen.color(term_data["color"])

    # 3. 绘制标题（中文名称）
    pen.up()
    pen.goto(0, 250)  # 移动到顶部
    pen.down()
    pen.write(term_data["name"], align="center", font=("SimHei", 60, "bold"))

    # 4. 绘制英文名称
    pen.up()
    pen.goto(0, 180)
    pen.down()
    pen.write(term_data["en_name"], align="center", font=("Arial", 20, "italic"))

    # 5. 绘制分隔线
    pen.up()
    pen.goto(-300, 150)
    pen.down()
    pen.forward(600)

    # 6. 绘制诗句
    pen.up()
    pen.goto(0, 50)
    pen.down()
    pen.write(term_data["poem"], align="center", font=("SimSun", 30, "normal"))

    # 7. 可以在这里添加更多装饰，例如根据节气绘制简单的图案
    # 这里我们绘制一个围绕中心的圆形作为装饰
    pen.up()
    pen.goto(0, -200)
    pen.down()
    pen.circle(50)


# --- 动画控制 ---
def animate翻页():
    """
    以翻页的方式循环展示所有节气。
    """
    current_index = 0
    while True:
        # 获取当前要展示的节气数据
        current_term = solar_terms_24[current_index]

        # 绘制当前节气的页面
        draw_term_page(current_term)

        # 更新索引，准备下一页
        current_index = (current_index + 1) % 24

        # 等待3秒，然后再翻到下一页
        time.sleep(3)


# --- 开始执行 ---
# 启动翻页动画
animate翻页()

# 保持窗口显示
turtle.done()
