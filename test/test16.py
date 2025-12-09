# random和time库初学者教程 - 猜数字游戏
import random
import time


def guess_number_game():
    # 生成1-100之间的随机数
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    print("欢迎来到猜数字游戏！")
    time.sleep(1)  # 暂停1秒增加交互感
    print(f"我已经想好了一个1到100之间的数字，你有{max_attempts}次机会来猜。")
    time.sleep(1)

    while attempts < max_attempts:
        try:
            # 获取用户输入
            guess = int(input(f"\n第{attempts + 1}次尝试，请输入你的猜测: "))

            # 检查猜测结果
            if guess == secret_number:
                print(
                    f"\n恭喜你！你在{attempts + 1}次尝试中猜对了数字{secret_number}！"
                )
                time.sleep(1)
                print("游戏结束，谢谢参与！")
                return
            elif guess < secret_number:
                print("太小了！", end=" ")
            else:
                print("太大了！", end=" ")

            # 随机等待0.5-1.5秒增加游戏体验
            time.sleep(random.uniform(0.5, 1.5))

            # 显示剩余尝试次数
            remaining = max_attempts - (attempts + 1)
            if remaining > 0:
                print(f"你还有{remaining}次机会。")

            attempts += 1
        except ValueError:
            print("请输入有效的数字！")
            time.sleep(0.5)

    # 如果用完所有尝试次数
    print(f"\n很遗憾，你没有在{max_attempts}次尝试内猜中数字。")
    time.sleep(1)
    print(f"正确答案是: {secret_number}")
    time.sleep(1)
    print("游戏结束，欢迎下次再来挑战！")


# 运行游戏
guess_number_game()
