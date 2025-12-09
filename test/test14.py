def calculate(a, b, tim):
    if tim == "add":
        return a + b
    elif tim == "sub":
        return a - b
    elif tim == "mul":
        return a * b
    elif tim == "div":
        if b == 0:
            print("错误:除数不能为0")
            return None
        return a / b
    else:
        print("错误：不支持的操作类型")
        return None


# calculate(4)


def doo(**cc):
    for key, value in cc.items():
        print(f"字典的键：{key},字典的值{value}")
        if key == "list":
            list1 = list(value)
            for item in list1:
                print(f"字典中的子列表的元素：{item}")


aa = {"name": "小明", "ags": "17"}
bb = {"room": "一楼", "list": [14, "14电脑", "实训室一"]}
doo(**aa)


def quality(a):
    if 1 <= a <= 25:
        return "D类"
    elif 25 < a <= 50:
        return "c类"
    elif 50 < a <= 75:
        return "B类"
    elif 75 < a <= 100:
        return "A类"
    else:
        return "你输入的值不正确"


str1 = quality(50)
print(str1)


raw_strings = [
    "Hello World!",
    "  Python 函数 入门  ",
    "Data Science is Fun\n",
    123,  # 非字符串类型（测试异常处理）
    "Hello Python 3.10",
]


def processlist(strng_list, bool_blank, bloo_upper):
    print(strng_list)

    del_black_strings = []
    new_len_list = []

    if not isinstance(strng_list, list):
        return "你输入的不是一个列表"

    else:
        for item in strng_list:
            if not isinstance(item, str):
                print("当前的item不是字符串")
                continue
            else:
                if bloo_upper:
                    item = item.upper()
                else:
                    item = item.lower()
                if bool_blank:
                    item = (
                        item.replace(" ", "")
                        .replace("\t", "")
                        .replace("\n", "")
                        .strip()
                    )
                new_len_list.append(len(item))
                del_black_strings.append(item)
        return del_black_strings, new_len_list


processlist(raw_strings, True, True)
