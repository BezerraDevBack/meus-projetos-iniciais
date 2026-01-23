import math
cat1 = float(input('Digite o valor do cateto oposto: '))
cat2 = float(input('Digite o valor do cateto adjacente: '))
hipo = math.hypot(cat1, cat2)
somacat = cat1 + cat2
total = somacat + hipo
print('A hipotenusa e: {:.2f}\n'
      'A soma dos catetos e: {}\n'
      'E o total da soma entre hipotenusa e catetos e: {:.2f}'.format(hipo, int(somacat), total))