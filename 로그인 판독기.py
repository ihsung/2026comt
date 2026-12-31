#아이디 비번 판독기

real_id = 'abc'
real_pw = '123'

while True:
    my_id = input('아이디: ')
    my_pw = input('비밀번호: ')

    if my_id == '':
        print('아이디를 입력하세요.')
    elif my_pw == '':
        print('비밀번호를 입력하세요.')
    elif real_id == my_id and real_pw == my_pw:
        print('로그인 성공!')
        break
    else:
        print('비밀번호가 틀립니다. 다시 입력하세요.')


# id 없을때 id 없다
# pw 없을떄 pw 없다
# 틀리면 id or pw 둘 중 하나 틀리다
# 성공하면 로그인 성공
# 로그인 성공할때까지 반복