def greeting_program():
    print("欢迎使用问候语程序！")
    print("请输入当前时间(0-23之间的整数):")
    try:
        time = int(input("当前时间"))
        if time >= 0 and time < 6:
            print("凌晨好！夜深了，注意休息。")
        elif time >= 12 and time < 14:
            print("中午好！记得吃午餐哦。")
        elif time >= 14 and time < 18:
            print("下午好！继续努力工作/学习吧。")
        elif time >= 18 and time < 22:
            print("晚上好! 今天过得怎么样?")
        elif time >= 22 and time <= 23:
            print("夜深好！早点休息，明天还要继续奋斗")
        else:
            print("输入的时间不正确，请输入0-23之间的整数。")
    except ValueError:
        print("错误：请输入一个有效的整数。")


greeting_program()
