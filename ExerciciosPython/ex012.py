preco = float(input('Qual valor a receber desconto?'))
desc = (preco * 5) / 100
vf = preco - desc
print(f'O valor com desconto e: R${vf:.2f}')