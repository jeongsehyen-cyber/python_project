
while True:
    try:
        num1 = int(input('첫번째 수 : '))
        break
    except ValueError:
        print('정수가 아닙니다')

while True:
    try:
        num2 = int(input('두번째 수 : '))
        break
    except ValueError:
        print('정수가 아닙니다')

while True:
    cal = input('사칙연산(+,-,/,X) : ')
    if cal == '+':
       print(f'{num1}+{num2}={num1+num2}')
       break
    if cal == '-':
       print(f'{num1}-{num2}={num1-num2}')
       break
    if cal == '/':
       print(f'{num1}/{num2}={num1/num2}')
       break
    if cal == 'X':
       print(f'{num1}X{num2}={num1*num2}')
       break
    else:
        print('잘못 입력되었습니다')
