height = float(input("請輸入身高（公尺）："))
weight = float(input("請輸入體重（公斤）："))

bmi = weight / (height ** 2)

print("你的 BMI 是：", bmi)

if bmi < 18.5:
    print("體重過輕")
elif bmi < 24:
    print("weight normal")
elif bmi < 27:
    print("Weight normal")
else:
    print("體重肥胖!")