# import math
# import random

# a = lambda radius: math.pi * radius**2
# area = a(5)
# print(f"半径为5的圆的面积是: {area:.2f}")


# add = lambda a, b: a + b
# result = add(5, 10)
# print(f"5+10 的和是：{result}")


# print(random.randint(1, 100))


# list1 = [11, 2, 7, 8, 31, 4, 15, 69, 10]
# list_len = len(list1)
# print(list_len)
# suijivalue = random.randint(0, list_len - 1)
# print(suijivalue)
# print(list1[suijivalue] * 2)

# suijivalue = [item * 2 for item in list1][random.randint(0, list_len - 1)]

# print(suijivalue)


# random_choice = random.choice(list1)
# print(random_choice)


# def random_choice(input_list):
#     return random.choice(input_list)


# new_list = [random_choice(list1) * 2 for _ in range(10)]
# print(new_list)


import random
import string


def generate_random_code(length: int = 6) -> str:
    """
    生成一个指定长度的随机字符串，包含数字、大写字母和小写字母。

    :param length: 生成字符串的长度，默认为6
    :return: 随机生成的字符串
    """
    # 1. 定义字符集：大小写字母 + 数字
    # string.ascii_letters 包含 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    # string.digits 包含 '0123456789'
    all_characters = string.ascii_letters + string.digits

    # 2. 使用 random.choices 从字符集中随机选择 'length' 个字符
    # random.choices(population, k) 会返回一个包含 k 个元素的列表
    random_chars = random.choices(all_characters, k=length)

    # 3. 将列表中的字符连接成一个字符串
    random_code = "".join(random_chars)

    return random_code


# --- 使用示例 ---
if __name__ == "__main__":
    # 生成一个6位的随机码
    qr_code = generate_random_code()
    print(f"生成的随机二维码字符串: {qr_code}")
