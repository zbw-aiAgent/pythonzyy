import wordcloud

# word 词
# cloud 云
# font 字体
# path 路径
# background 背景
# size 尺寸
wc = wordcloud.WordCloud(
    font_path="library/hanyishiwei55u.ttf",
    max_words=500,
    max_font_size=40,
    background_color="yellow",
)

# open 打开
# encoding 编码
file = open(r"library/西游记概要.txt", encoding="utf-8")

xy_str = file.read()
# 关闭文件读取
file.close()
# generate 生成
wc.generate(xy_str)
wc.to_file("xiyou.jpg")
