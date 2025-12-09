import wordcloud
import numpy as np
from PIL import Image

picture = Image.open("library/wukong.png")

mk = np.array(picture)

wc = wordcloud.WordCloud(
    font_path="library/hanyishiwei55u.ttf",
    mask=mk,
    max_words=500,
    background_color="white",
)

# open 打开西游记概要.txt文件
file = open(r"library/西游记概要.txt", encoding="utf-8")
# 读取文件内容
xy_str = file.read()
# 关闭文件
file.close()
# 加载词云图用到的文案
wc.generate(xy_str)
# 生成词云图 保存到wukong1.png
wc.to_file("library/wukong1.png")
