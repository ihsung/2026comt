num = input('소수점 위 3자리와 소수점 아래 2자리 이진수 입력: ')
num = float(num)

part100 = int(num//100)*2**2
part10 = int((num//10)%10)*2
part1 = int(num%10)*1
part01 = (float(int(((num*100)//10)%10)))*2**(-1)
part001 = (float(int((num*100)%10)))*2**(-2)


print('변환된 10진수 값: %.2f' %(part100+part10+part1+part01+part001))
