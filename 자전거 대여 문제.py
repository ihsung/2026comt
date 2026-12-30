age = int(input('나이를 입력하시오: '))

if age >= 16:
    print('야간 대여가 가능합니다.')
    import random
    evnt = random.choice(['앞','뒤'])
    print('이벤트 발생!:',evnt)
    if evnt == '앞':
        print("당첨: 대여료가 무료입니다.")
    else:
        print("꽝: 대여료 1,000원 입니다.")
        
elif age >= 10 and age <= 15:
    isp = input('보호자 동반 여부(예 or 아니요)입력: ')
    if isp == '예':
        print('야간 대여 가능')
    else:
        print('야간 대여 불가능')

else:
    print('보호자 동반 여부와 관계없이 야간 대여 불가능합니다.')