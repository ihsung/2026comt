KG = float(input('체중(kg) 입력 >> '))
CM = float(input('키(cm) 입력 >> '))

CMM = CM/100
BMI = KG/(CMM*CMM)

print("\nBMI : ",BMI)