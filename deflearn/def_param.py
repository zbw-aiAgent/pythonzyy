# 参数的传递
# 1.位置传递
def test_params(a, b, c):
    print(a)
    print(b)
    print(c)


# test_params(1, 2, 3)


# # 2.关键字传递
# test_params(a=1, b=2, c=3)


# 3.默认值传递
def test_params2(a, b, c=10):
    print(a)
    print(b)
    print(c)


test_params2(1, 2)


# 4.(1)包裹传递
def test_params3(*args):
    print(args)
    print(type(args))


test_params3(1, 2, 3, 4, 5, 6, 7, 8, 9)

test_params3("a", 1, 1.2, bool(0))
# 不封装  没有索引
# 不封装  取值麻烦
# 元组的好处 有了索引
# 元组的好处 for循环


# (2)
def test_params4(**kwargs):
    print(kwargs)
    print(type(kwargs))


# 5.(1)元组解包裹传递
# 使用*号对实参解包裹，将实参拆分成多个值
tuple1 = (1, 2, 3)
test_params3(
    *tuple1
)  # 当传递的是元组（1,2,3）的时候，变量名前面加上*号，就是对元组进行解包裹


test_params4(a=1, b="你好", f=1.75, g=True)
# 5.(1)字典解包裹传递
dict1 = {"name": "小明", "age": 18}
test_params4(**dict1)


# 混合传递
def tt_param(a, b, c=10, *args, **kwargs):
    print(a, b, c, args, kwargs)


# 1.优先按照位置传递
# 2.按照关键字传递
# 3.按照默认值传递
# 最后按照包裹

tt_param(1, 2)
tt_param(1, 2, c=20)
tt_param(b=1, a=2)
tt_param(1, 2, 3, "a", "b")
tt_param(4, 5, 6, "a", "b", k=3.14)
tt_param([1, 2, 3], 4, 5, 6, 7, 8, p=9)
