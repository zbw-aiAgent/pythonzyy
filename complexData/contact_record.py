# 1.定义一个变量，用于保存所有联系人。原因：多数功能都涉及操作联系人列表。
# 2.初始状态的联系人列表式空列表，需要调用增加联系人的方法进行添加
# 3.[{},{}]每一个联系人的多条信息存在映射关系，所以联系人需要封装成字典
# 4.通过print（）函数输出手机通讯录的功能菜单
# 5.通过while语句控制用户使用手机通讯录，当用户选择序号6的时候--》break退出循环
# 6.在循环内部，通过input()函数接收输入的序号，在通过if-else-else语句判断走不同的分支流程


# 编写代码

from typing import Dict, List

person_infos: list[Dict[str, str]] = []

print("=" * 20)
print("欢迎使用手机通讯录：")
print("1.添加联系人")
print("2.查看通讯录")
print("3.删除联系人")
print("4.修改联系人")
print("5.查找联系人")
print("6.退出")
print("=" * 20)


# 添加联系人的方法
def add_person():
    per_name = input("请输入联系人的姓名")
    per_unm = input("请输入联系人的手机号：")
    per_email = input("请输入联系人的邮箱：")
    per_address = input("请输入联系人的地址:")
    if per_name.split() == "":
        print("请输入联系人的姓名")
    elif per_unm.split() == "":
        print("请输入联系人的手机号")
    else:
        per_dict = {}
        per_dict.update(姓名=per_name, 手机号=per_unm, 邮箱=per_email, 地址=per_address)
        person_infos.append(per_dict)
        print("添加联系人成功！")


# 2.查看通讯录
def read_records():
    if len(person_infos) == 0:
        print("您当前的通讯录是空的！！")
    else:
        for item in person_infos:
            per_dict = dict(item)
            for key, value in per_dict.items():
                print(f"{key} :{value}")


# 3.删除通讯录
def dle_contact():
    if len(person_infos) == 0:
        print("您当前的通讯录是空的！！")
    else:
        del_name = input("请输入要删除的联系人的姓名:")
        for item in person_infos:
            per_dict = dict(item)
            for key, value in per_dict.items():
                if value == del_name:
                    person_infos.remove(item)
                    print("删除联系人成功！")
                else:
                    print("你要删除的联系人不在通讯录！")


# 4.更新联系人
def update_contact():
    if len(person_infos) == 0:
        print("您当前的通讯录是空的！！")
    else:
        modify_name = input("请输入你要修改的名字：")
        # found是找到了的
        found = False
        # enumerate枚举的意思 第一个返回index索引值 第二个返回index对应位置的itm
        for i, item in enumerate(person_infos):
            if modify_name == item["姓名"]:
                new_name = input("请输入新的姓名：")
                new_num = input("请输入新的手机号：")
                new_email = input("请输入新的邮箱地址：")
                new_address = input("请输入新的地址：")
                person_infos[i].update(
                    姓名=new_name, 手机号=new_num, 邮箱=new_email, 地址=new_address
                )
                print("联系人修改成功")
                found = True
                break
        if not found:
            print("没有在通讯录找到需要修改的联系人")

        # for item in person_infos:
        #     per_dict = dict(item)
        #     for key, value in per_dict.items():
        #         if value == modify_name:
        #             person_infos.remove(item)
        #             pp_dict = {}
        #             new_name = input("请输入新的姓名：")
        #             new_num = input("请输入新的手机号：")
        #             new_email = input("请输入新的邮箱地址：")
        #             new_address = input("请输入新的地址：")
        #             pp_dict.update(
        #                 姓名=new_name,
        #                 手机号=new_num,
        #                 邮箱=new_email,
        #                 地址=new_address,
        #             )
        #             person_infos.append(pp_dict)
        #             print("联系人修改成功！")


# 查询联系人
def query_contact():
    if len(person_infos) == 0:
        print("您当前的通讯录是空的！！")
    else:
        query_name = input("请输入你要查找的联系人：")
        for item in person_infos:
            per_dict = dict(item)
            if query_name in per_dict.values():
                for key, value in per_dict.items():
                    print(f"{key}:{value}")
            else:
                print("你要查询联系人不存在！")


while True:
    input_num = input("请输入功能序号：")
    if input_num == "1":
        add_person()
    elif input_num == "2":
        read_records()
    elif input_num == "3":
        dle_contact()
    elif input_num == "4":
        update_contact()
    elif input_num == "5":
        query_contact()
    elif input_num == "6":
        break
    else:
        print("你输入的查询序号不对！")
