#로또 번호 생성기
# 1부터 45 사이의 숫자 6개를 뽑아 리스트에 저장
# 중복 없이

import random
lotto = []

i = 0
while len(lotto) < 6:
    num = random.randint(1,45)
    check = True
    for x in lotto:
        if x == num:
            check = False
    if check == True:
        lotto.append(num)
    i = i + 1
    
print(lotto)


print(random.samples(range(1,46),6))