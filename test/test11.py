a = {
    "books": {
        "title": "Python编程从入门到实践",
        "author": {
            "name": "埃里克·马瑟斯",
            "nationality": "美国",
            "other_works": ["《Python编程：快速上手》", "《数据可视化实战》"],
        },
        "publisher": "人民邮电出版社",
        "publish_date": "2021-05-01",
        "isbn": "9787115546081",
    },
    "content_summary": "本书分为基础篇和项目篇，基础篇讲解Python语法和核心概念，项目篇通过3个实战项目帮助读者巩固技能",
    "chapters": {
        "chapter_num": 1,
        "title": "Python基础",
        "sections": ["1.1 安装Python", "1.2 第一个Python程序", "1.3 变量和数据类型"],
        "key_points": ("变量命名规则", "字符串操作", "数值类型转换"),
    },
}
for key, value in a.items():
    print(f"建： { key} == 值：{value} ")
    if key == " books":
        books_dict = dict(value)
        for k, v in books_dict.items():
            print(f"books字典下的键是：{k},值是：{v}")
            if k == "author":
                author_dict = dict(v)
                for k2, v2 in author_dict.items:
                    print(f"author_dict字典下的键是：{k2},值是{v2}")
                    if k2 == "other_works":
                        other_works_list = list(v2)
                        for item in other_works_list:
                            print(f"other_works_list 中元素：{item}")
    elif key == "content_summary":
        print(f"content_summary对应的值是：{value}")
    elif key == "chapters":
        chapters_dict = dict(value)
        for k, v in chapters_dict.items():
            print(f"chapters_dict字典下的键是：{k},值是：{v}")
            if k == "sections":
                sections_list = list(v)
                for item in sections_list:
                    print(f" sections_list中元素：{item}")
            elif k == "key_points":
                key_points_tp = tuple(v)
                for item in key_points_tp:
                    print(f"key_points_tp中元素：{item}")
