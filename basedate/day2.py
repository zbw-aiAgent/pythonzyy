temp_value = input("请依次输入温度数值与标识 （C/K):")
if temp_value[-1] == "C":
    kelvin = int(temp_value[:-1]) + 273.15
    print("转化为开尔文，结果为%.f" % kelvin)
elif temp_value[-1] == "K":
    centi = int(temp_value[:-1]) - 273.15
    print("转化为摄氏度，结果为%.f" % centi)
else:
    print("输入错误")
