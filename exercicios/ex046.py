from time import sleep

print('Contagem regressiva para o ano novo')
for i in range(10, -1, -1):
    sleep(1)
    print(i)
print('Feliz Ano Novo!')
