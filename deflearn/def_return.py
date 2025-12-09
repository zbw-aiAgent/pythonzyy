# 函数中的  return "返回值"   break中断
# 函数中执行到return时，直接将值返回。return下面在写代码就不会执行了


def is_capital(words):
    if ord("a") < ord(words) < ord("z"):
        return "words属于26个小写字母"
    elif ord("A") < ord(words) < ord("Z"):
        return "words属于26个大写字母"
    else:
        return "你输入的不属于英语字母"


print(is_capital("p"))

a = 1, 2, 3
print(isinstance(a, tuple))


def move(x, y, z, step):
    nx = x + step
    ny = y - step
    z - z * step
    return (
        nx,
        ny,
    )


a, b, c = move(50, 50, 50, 5)
resut = move(50, 50, 50, 5)

print(f"a的值：{a}  b的值：{b} z的值：{c}")
