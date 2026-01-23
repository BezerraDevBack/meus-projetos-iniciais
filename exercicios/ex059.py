num1 = input('Digite um número: ')
num2 = input('Digite outro número: ')
while True:
    print('''Escolha uma das opções abaixo:
[1] Somar
[2] Multiplicar
[3] Maior
[4] Novos números
[5] Sair do programa''')
    opcao = input('Qual a sua opção?')
    if opcao == '1':
        print(f'A soma entre {num1} e {num2} é {int(num1) + int(num2)}.')
    elif opcao == '2':
        print(f'O resultado de {num1} x {num2} é {int(num1) * int(num2)}.')
    elif opcao == '3':
        if num1 > num2:
            maior = num1
        else:
            maior = num2
        print(f'Entre {num1} e {num2}, o maior é {maior}.')
    elif opcao == '4':
        num1 = input('Digite um número: ')
        num2 = input('Digite outro número: ')
    elif opcao == '5':
        print('Finalizando...')
        break
    else:
        print('Opção inválida. Tente novamente.')