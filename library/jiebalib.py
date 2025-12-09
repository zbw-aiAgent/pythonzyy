import jieba


str1 = "我喜欢python"
# seg_list = jieba.cut(str1, cut_all=True)

aa = jieba.lcut(str1)
print(aa)

jieba.add_word("很认真")
seg_list2 = jieba.lcut("今天学习很认真！")
print(seg_list2)
