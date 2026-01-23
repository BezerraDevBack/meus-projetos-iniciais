pagamento = float(input('Digite o valor do produto: R$ '))
formaPagamento = input(
    'Digite a forma de pagamento:\n Credito [c] ate 2x sem juros\n Debito [d]\n Dinheiro [i]\n Credito [cj] acima de 2x com juros').strip().lower()
if formaPagamento == 'c':
    parcelas = int(input('Digite o numero de parcelas: '))
    if parcelas > 2 or parcelas <= 0:
        print(f'O valor de pagamento e: R${pagamento:.2f}')
    else:
        print(f'O valor de pagamento e: R${pagamento / parcelas:.2f}')
elif formaPagamento in ['d', 'i']:
    print(f'O valor de pagamento e: R${pagamento:.2f}')
elif formaPagamento == 'cj':
    parcelas = int(input('Digite o numero de parcelas: '))
    if parcelas > 2:
        print(f'O valor de pagamento e: R${(pagamento * 1.20) / parcelas:.2f}')
    else:
        print('Opcao invalida! Tente novamente')
else:
    print('Opcao invalida! Tente novamente')
