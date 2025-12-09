# 使用列表存储多个学生（动态、有序、可重复）
students_list = ["张三", "李四", "王五"]
print("初始学生列表:", students_list)

# 添加新学生
students_list.append("赵六")
students_list.insert(1, "钱七")  # 在索引1位置插入
print("添加学生后:", students_list)

# 删除学生
removed_student = students_list.pop(2)  # 移除索引2的学生
print(f"移除的学生: {removed_student}")
print("移除后列表:", students_list)

# 修改学生信息
students_list[0] = "张老三"
print("修改后列表:", students_list)

# 遍历学生列表
print("\n所有学生:")
for i, student in enumerate(students_list, 1):
    print(f"{i}. {student}")

# 列表排序
students_list.sort()
print("按姓名排序后:", students_list)

# 列表推导式示例
student_lengths = [len(name) for name in students_list]
print("学生姓名长度:", student_lengths)
