a = {
    "learn_all": "学习coze方法大全",
    "count": 6,
    "learn_func": {"test": "练习", "seprater": "实操", "relearn": "复习"},
    "learn_script": [
        "学 coze 的具体步骤和方法。",
        "研习 coze 的重点和技巧。",
        "探究 coze 的途径和案例。",
        "钻研 coze 的深度和专注点。",
        "研习 Coze 的差异和注意事项。",
        "探究 Coze 的拓展和深入方向。",
    ],
}
for key, value in a.items():
    print(f"建： { key} == 值：{value} ")
    if key == "learn_all":
        a["learn_all"] = "学习coze方法大全"
    elif key == "count":
        a.update({"count": 10})
    elif key == "learn_func":
        zi_dict = a.get("learn_func")
        for k, v in dict(zi_dict).items():
            print(f"子字典的键：{k} == 子字典的值：{v}")
    elif key == "learn_script":
        zi_list = a.get("learn_script")
        for item in list(zi_list):
            print(f"子列表的元素：{item}")

for key, value in a.items():
    print(f"键：{key} === 值：{value}")
