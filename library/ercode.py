import random


def verifycode():
    code_str = ""
    for i in range(
        6
    ):  # 循环6次，每次随机取a-z，A-Z，0-9中的一个，一共6个，例如：kz6dQr
        state = random.randint(1, 3)  # 每次循环随机生成一个状态码 分别是 1 2 3
        if state == 1:  # 如果状态码为1，随机生成一个数字，并拼接到
            first_num_state = random.randint(0, 9)
            code_str += str(first_num_state)
        elif state == 2:
            seconde_upper_char = random.randint(65, 90)
            code_str += chr(seconde_upper_char)
        elif state == 3:
            third_lower_char = random.randint(97, 122)
            code_str += chr(third_lower_char)
    return code_str


result = verifycode()
print(result)
