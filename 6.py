weight = float(input("Введите вес в фунтах: "))
height = float(input("Введите рост в дюймах: "))

bmi = (weight / (height ** 2))*703
print (round(bmi,2))
