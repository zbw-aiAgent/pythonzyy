def testDict(**kwargs):
    for key, value in kwargs.items():
        print(f"字典的键：{key},字典的值{value}")
        if key == "list":
            list1 = list(value)
            for item in list1:
                print(f"字典中的子列表的元素：{item}")


aa = {
    "name": "xxxxx",
    "list": ["python", "1.75"],
}
testDict(**aa)
bb = {"room": "一楼", "list": [14, "14电脑", "实训室一"]}
testDict(**bb)


data = {
    "ID": "7179113287580188712",
    "LatestUpdateTime": "1761103292",
    "Content": "<em>刘德华</em>（Andy Lau），1961年9月27日出生于中国香港新界大埔镇泰亨村，籍贯广东江门，华语影视男演员、流行乐歌手、电影监制、制片人、作词人。",
    "HeadImageList": [
        {
            "Height": 1471,
            "URL": "//p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/ca46fd9d04414599bb4e137a0057c7ae~tplv-xv4ileqgde-image.image",
            "Width": 1044,
        },
        {
            "Height": 2832,
            "URL": "//p3-sdbk2-media.byteimg.com/tos-cn-i-xv4ileqgde/c969372cfad9404a8aab4b1f9a2a8c99~tplv-xv4ileqgde-image.image",
            "Width": 2756,
        },
    ],
    "Subtitle": "中国香港男演员、歌手",
    "Title": "<em>刘德华</em>",
    "DocID": "7179113287580188712",
}
data["height"] = 1.8
data["ID"] = 123456
for key, value in data.items():
    print(f"字典的键：{key},字典的值{value}")
    if key == "HeadImageList":
        if isinstance(value, list):
            img_list = list(value)
            img_list.pop()
            img_list[0]["URL"] = "http://www.baidu.com"
            for item in img_list:
                print(f"子列表中的item是:{item}")
print()

for key in data.keys():
    print(f"键：{key}")
print()

data["height"] = 1.8
print(data)
print()

data["ID"] = 123456
print(f"更新后的ID：{data['ID']}")
print()

del data["HeadImageList"][1]
print("更新后的HeadImageList：", data["HeadImageList"])
print()

data["HeadImageList"][0]["URL"] = "http://www.baidu.com"
print("最终HeadImageList：", data["HeadImageList"])
print()
