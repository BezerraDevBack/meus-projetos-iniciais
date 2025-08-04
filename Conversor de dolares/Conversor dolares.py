print ("Bem-vindo ao conversor de dolares para reais!")
print ("Digite o valor em reais que deseja converter para dolares: R$")
valor_reais = float(input())
valor_dolares = valor_reais / 5.51 # Supondo que 1 dólar = 5.51 reais (valor verificado em 21/06/2025)
convertido = valor_dolares
print (f"O valor em dolares é: US${convertido:.2f}") # Exibe o valor convertido com 1 casas decimais
print ("Obrigado por usar o conversor de dolares!")