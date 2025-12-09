gusess_num = int(input("请输入一个数字："))
gusess_count = 1

guess_zd = int(input("请输入你要猜的次数："))

while gusess_count <= guess_zd:
    gusess_input_num = int(input("请输入你要猜的数字："))

    if 1 <= gusess_input_num <= 100:
        if gusess_input_num == gusess_num:
            print(f"你猜对了，你猜了{gusess_num}次")
            break
        elif gusess_input_num < gusess_num:
            print("你猜的数字比设定的数字小了,你猜了{gusess_count}次")
        elif gusess_input_num > gusess_num:
            print("你猜的数字比设定的数字大了，你猜了{gusess_count}次")
        gusess_count += 1
    else:
        print()
