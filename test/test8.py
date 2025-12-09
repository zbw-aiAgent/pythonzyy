a = (
    2,
    2.2,
    "2",
    "学习",
    "ss",
    bool("55"),
    [
        666,
        "不好",
        (
            2,
            33,
            66,
        ),
    ],
    {"name": "小明"},
    (666, 555),
)
for item in a:
    print(f"元组中的每一个元素是:{item}")

info = ["汉族", "爱好篮球", "群众"]
bb = {"name": "小明", "age": "18", "length": 1.85, "islernpython": True, "info": info}
for test in bb:
    print(
        f"建：{"name","age","length","islernpython", "info"} 值：{"小明","18",1.85,True, info}"
    )
cc = {"name": "小明", "age": "18", "length": 1.85, "islernpython": True, "info": info}
for test, v in bb.items():
    print(f"元组中的每一个元素是: {test},{v} ")
