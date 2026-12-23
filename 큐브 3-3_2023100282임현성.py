num = int(input('n*n*n에서 n의 값 입력: '))

whole = num*num*num
side = 6*num*num*num
hid = 6*num*num*(num-1)
stick = side-hid

print(num,'*',num,'*',num,'로 구성된 큐브의 전체 개수는',whole,'개 입니다.')
print(num,'*',num,'*',num,'로 구성된 큐브의 전체 조각의 면수는',side,'개 입니다.')
print(num,'*',num,'*',num,'로 구성된 큐브의 숨겨진 조각의 면수는',hid,'개 입니다.')
print(num,'*',num,'*',num,'로 구성된 큐브의 보이는 면에 스티커를 붙이기 위한 스티커의 개수는',stick,'개 입니다.')