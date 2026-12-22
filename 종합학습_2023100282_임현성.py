print('입력하는 실수는 소수점 4자리 까지 표현제한')
a = float(input('실수인 가로or큰반지름(R)을 입력하시오: '))
b = float(input('실수인 세로or작은반지름(r)을 입력하시오: '))
h = float(input('실수인 높이를 입력하시오: '))

Area_square = a**2
Area_rectangle = a*b
Area_triangle = 0.5*h*b
Area_parallelogram = h*b
Area_trapezoid = h*((a+b)/2) 
Area_rectangularbox = a*b*h
Area_cube = h**3
Area_circularring = 3.14*(a**2-b**2)

print('\nSquare의 한변의 길이는 %.4f 이고 넓이는 %.4f' %(a , Area_square))
print('Rectangle의 가로의 길이는 %.4f, 세로의 길이는 %.4f 이고, 넓이는 %.4f' %(a, b, Area_rectangle))
print('Triangle의 밑변의 길이는 %.4f, 높이의 길이는 %.4f 이고, 넓이는 %.4f' %(b, h, Area_triangle))
print('Parallelogram의 밑변의 길이는 %.4f, 다른변의 길이는 %.4f 이고, 높이는 %.4f, 넓이는 %.4f' %(b, a, h, Area_parallelogram))
print('Trapezoid의 윗변의 길이는 %.4f, 밑변의 길이는 %.4f 이고, 높이는 %.4f, 넓이는 %.4f' %(a, b, h, Area_trapezoid))
print('Rectangular Box의 가로의 길이는 %.4f, 세로의 길이는 %.4f 이고, 높이는 %.4f, 넓이는 %.4f' %(a, b, h, Area_rectangularbox))
print('CUBE의 한변의 길이는 %.4f, 넓이는 %.4f' %(h, Area_cube))
print('Circular Ring의 큰반지름의 길이는 %.4f, 작은반지름의 길이는 %.4f 이고, 넓이는 %.4f' %(a, b, Area_circularring))