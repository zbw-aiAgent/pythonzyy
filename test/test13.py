# str_1 = "我们一起学习人工智能，pyhon是基础"
# str_list = str_1.split("，")
# print(str_list)
# aa = str_1.replace("人工智能", "AI")
# print(aa)
# print(str_1[::3])
# xk = "爬虫"
# bb = str_1[4:9]
# print(bb)
# print(f"我们一起学习人工智能，pyhon{xk}是基础")
# str_3 = "我们一起学习人工智能，pyhon{}是基础".format(xk)


# str_1 = "我们一起学人工智能,pyhon是基础"
# str_list = list(str_1)
# print("转换后的列表：", str_list)
# str_list.append("你好")
# print("添加'你好'后的列表：", str_list)
# kk = str_list.index("学")
# str_list.insert(kk + 1, "超级")
# result_str = "#".join(str_list)
# print("拼接后的字符串：", result_str)


# a = {
#     "output": {
#         "explain": "鸭子；鸭肉",
#         "picPrompt": "一只黄色的小鸭子在绿色的草地上摇摇摆摆地走着，旁边有一个小水洼，水里还有几只鸭子在游泳",
#         "example": [
#             {
#                 "english": "I see a duck in the pond.",
#                 "chinese": "我在池塘里看到一只鸭子。",
#             },
#             {"english": "The duck can swim fast.", "chinese": "这只鸭子能游得很快。"},
#             {
#                 "english": "A little duck is following its mother.",
#                 "chinese": "一只小鸭子正跟着它的妈妈。",
#             },
#         ],
#     }
# }
# for key, value in a.items():
#     print(f"建： { key} == 值：{value} ")
#     if key == "output":
#         output_dict = dict(value)
#         for k, v in output_dict.items():
#             print(f"output字典下的键是：{k},值是：{v}")
#             if k == "example":
#                 example_list = list(v)
#                 for item in example_list:
#                     print(f" example_list中元素：{item}")
#                     exa_dict = dict(item)
#                     for exakey, esavalue in exa_dict.items():
#                         print(f"exa_dict字典下的键是：{exakey},值是：{esavalue}")


data = [
    {
        "sitename": "抖音百科",
        "summary": "人工智能（英文名：Artificial Intelligence，英文缩写：AI）是一门综合了计算机科学、控制论、信息论、神经生理学、心理学、语言学、哲学等多种学科互相渗透而发展起来的一门交叉学科，它通过计算机去模拟人的思...",
        "title": "人工智能(跨学科跨领域的融合学科)-百科",
        "url": "https://m.baike.com/wiki/%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD/22914416",
    },
    {
        "sitename": "编程狮W3Cschool",
        "summary": "人工智能（Artificial Intelligence，简称 AI）是研究通过计算机程序或机器模拟、实现人类智能的技术和方法的科学，涵盖机器学习、深度学习等核心技术，在多领域有广泛应用，具有多种优势。",
        "title": "AI 是什么意思?一文读懂人工智能的核心概念",
        "url": "http://m.toutiao.com/group/7543559537354211874/",
    },
]
for item in data:
    data = dict(item)
    for exakey, esavalue in data.items():
        print(f" data字典下的键是：{exakey},值是：{esavalue}")
