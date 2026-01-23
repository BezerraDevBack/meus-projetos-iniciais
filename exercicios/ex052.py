num = int(input('Digite um numero inteiro: '))
primo = True
for i in range(2, num -1 ):
    if num % i == 0:
        primo = False
if primo:
    print(f'O numero {num} e primo')
else:
    print(f'O numero {num} nao e primo')
