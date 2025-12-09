# 实现用户登录注册的功能
# main(): 程序的主入口


def change_flag():
    # 打开flag文件 以"w"的模式写入数据，这时会直接覆盖flag中的内容

    file = open("fileleam/flag", "w")
    file.write("1")
    file.close()


def init():
    file = open("fileleam/u_root", "w")
    root = {"root_name": "root", "root_pwd": "123456"}
    file.write(str(root))
    file.close()
    print("存入管理员信息到u_root文件中成功！")


def init1():
    file = open("fileleam/use", "w")
    roos = {"name": "xm", "age": 18, "school": "shg"}
    file.write(str(roos))
    file.close()
    print("存入管理员信息到use文件中成功！")


def print_menu():
    print("---用户选择---")
    print("1-管理员登录")
    print("2-普通用户登录")
    print("------------------")


# 管理员登录的方法
def root_login():
    while True:
        print("*******欢迎来到管理员登录界面*********")
        root_name = input("请输入管理员的用户名：")
        root_psd = input("请输入管理员密码：")
        file = open("fileleam/u_root")
        root_dict = eval(file.read())
        # 判断用户名和密码是否正确
        # 管理员账号和管理员密码同时正确，等于管理账号正确
        if root_name == root_dict["root_name"] and root_psd == root_dict["root_pwd"]:
            print("恭喜您，管理员登录成功！")
            # 跳出管理员登录while循环
            break
        else:
            print("抱歉，用户名或密码错误")


import os


def user_register():
    user_name = input("请输入用户账号")
    user_psd = input("请输入密码")
    user_nickname = input("请输入昵称：")
    path = "fileleam/user_infos/"
    # 在fileLearn下创建文件夹user_infos:原因是fileLearn下没有user_infos文件夹,所以调用open方法的时候会自动创建对应的文件夹
    # 也会自动创建对应的user_name为名字的文件
    if os.path.exists(path) == False:
        os.makedirs(path)
    path = path + user_name
    file = open(path, "w")
    user_dict = {
        "user_name": user_name,
        "user_psd": user_psd,
        "user_nicknam": user_nickname,
    }
    file.write(str(user_dict))
    file.close()
    print("用户注册成功")


def user_login():
    while True:
        flag = 0
        print("*****欢迎来到普通用户登录界面*****")
        user_name = input("请输入账号")
        user_psd = input("请输入密码")
        user_name_list = os.listdir("fileleam/user_infos")
        for info in user_name_list:
            if info == user_name:
                file_user_name = open("fileleam/user_infos" + info)
                user_info_dict = eval(file_user_name.read())
                if user_psd == user_info_dict["user_psd"]:
                    print("恭喜你，登录成功")
                    break
                else:
                    print("抱歉，密码错误")
                    break
        else:
            print("抱歉，用户名不存在，您还没有注册！")
            if flag == 1:
                break
            elif flag == 0:
                continue


# 用户选择的登录的类型
def user_select():
    while True:
        # 用户输入选择类型
        user_select_type = input("请选择你的用户类型：")
        # 如果是1 代标的是管理员
        if user_select_type == "1":
            root_login()
            # break是跳出while循环
            break
        # 如果说2 代表的是普通用户
        elif user_select_type == "2":
            while True:
                select_word = input("请问您是否需要注册?(y/n)")
                # 用户输入y或者Y，进行用户注册的操作
                if select_word == "y":
                    print("普通用户注册！")
                    # 用户注册的方法
                    user_register()
                    break
                elif select_word == "n" or select_word == "N":
                    print("普通用户登录")
                    break
                else:
                    print("输入有误")
                    # 继续循环
                    continue
                # 普通用户登录的操作

            break
        else:
            print("输入有误")


# 获取程序第一次进入时标识
def first_in():
    flag = open("fileleam/flag")
    word = flag.read()
    flag.close()
    return word


def main():
    # 打开flag文件 里面存的是用户是否是第一次登录的信息的标志

    # word是读取出来的标志
    word = first_in()
    print(word)
    if word == "0":
        print("首次启动！")

        # 修改flag文件中的标志
        change_flag()
        # 初始化管理员的账号信息
        init()
        print_menu()
        user_select()
    elif word == "1":
        print("欢迎回来")
        # 打印提示菜单
        print_menu()
        # 用户选择登录类型
        user_select()


main()
