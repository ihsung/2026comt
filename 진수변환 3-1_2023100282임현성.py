num = input('세자리 이진수 입력: ')
num = int(num)

part100 = (num//100)*2**2
part10 = ((num//10)%10)*2
part1 = (num%10)*1

print('변환된 10진수 값: ', part100+part10+part1)