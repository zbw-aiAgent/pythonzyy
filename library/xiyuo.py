import jieba

file = open(r"library/西游记概要.txt", "+r", encoding="utf-8")
xy_string = file.read()
file.close()
print(xy_string)
jieba.add_word("孙悟空")
jieba.add_word("猪八戒")
words = jieba.lcut(xy_string)


words = jieba.lcut(xy_string)

counts = {}

for word in words:
    if len(word) == 1 or isinstance(word, int):
        continue
    elif word == "行者" or word == "大圣" or word == "老孙" or word == "孙悟空":
        real_word = "孙悟空"
    elif word == "师傅" or word == "三藏" or word == "长老" or word == "唐僧":
        real_word == "唐僧"
    elif word == "悟能" or word == "猪八戒" or word == "呆子" or word == "八戒":
        real_word = "八戒"
    elif word == "悟净" or word == "沙和尚" or word == "沙师弟" or word == "沙僧":
        real_word = "沙僧"
    else:
        real_word = word
    counts[real_word] = counts.get(real_word, 0) + 1

print(counts)

excludes = {"这个", "那里", "怎么", "我们", "不知", "俩个", "什么", "这一难"}

for word in excludes:
    if word in counts.keys():

        del counts[word]

items = list(counts.items())
items.sort(key=lambda x: x[1], reverse=True)

for i in range(10):
    word, count = items[i]
    print(f"{word}   出现的次数：{count}")
