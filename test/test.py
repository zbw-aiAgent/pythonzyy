temp_vale = input("请依次输入温度数值与标识（C/K）:")
if temp_vale[-1] == "C":
    kelvin = int(temp_vale[:-1]) + 273.15
    print("转化为开尔文，结果为%.f " % kelvin)
elif temp_vale[-1] == "K":
    centi = int(temp_vale[:-1]) - 273.15
    print("转化为摄氏度，结果为%.f" % centi)
else:
    print("输入错误")
