# 1.默认有五个聊天机器人储存在内部 （问答） 键值对
# 2.聊天机器人具有训练模式，进入训练模式，会将用户提出的问题和答案加入 （知识库）
# 3.聊天机器人具有聊天模式，进入聊天模式，用户输入问题，机器人去知识库搜索问题的答案


problem_dict = {
    "诗仙是谁": "李白",
    "三十六计是什么": "瞒天过海",
    "万园之园是什么": "圆明园",
    "中国的母亲河": "黄河",
    "中国的天府之国": "四川",
}

iswork = True  # 是否工作的标记
flag = "c"


# question是要训练的问题， answer是要训练的答案
def train(question, answer):
    problem_dict[question] = answer
    print(f"小智：训练成功，我现在会回答{len(problem_dict)}个问题！")

    num = 1
    for key, value in problem_dict.items():

        print(f"我会的问题：{num}.{key},对的答案：{value}")
        num += 1


#  exchange 交换
def exchange(words):
    global iswork
    for key in problem_dict.keys():
        if key == words:
            print(f"小智：{problem_dict[key]}")
            iswork = True
            break
        else:
            iswork = False
    if not iswork:
        print("小智：抱歉，您问的问题我不会！")
        iswork = True  # 更新工作状态


print("小智:你好，我是小智！")
# flag 标记
# 1.flag的值为c或者t的时候 while循环条件成立
# 2.flag的值为q的时候 while循环条件不成立
while flag == "c" or flag == "t":
    input_flag = input("你可以选择和我聊天（c）训练对话（t）让我离开（q）\n 我：")
    if input_flag in ["c", "t", "q"]:
        flag = input_flag
    if input_flag == "t":
        question = input("请输入你的问题:")
        answer = input("请输入您的问题的答案:")
        train(question=question, answer=answer)
        continue
    elif input_flag == "c":
        if len(problem_dict) == 0:
            print("小智:我现在还不会回答问题，请先训练我！")
        else:
            chat_word = input("小智：很开心和你聊天，你想问我什么！\n 我:")
            exchange(chat_word)
    elif input_flag == "q":
        print("退出聊天！ \n小智：好的，下次再见！")
        break
    else:
        print("您输入的指令是错误的！！！")
