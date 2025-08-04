'Escreva um programa que leia um valor em metro e exiba a convercao em centimetros e milimetros'
m = int(input('Quantos metros quer converter?'))
cen = m * 100
min = m * 1000
print('{} metros e igual a:\n{} centimetros\n{} milimetros'.format(m, cen, min))