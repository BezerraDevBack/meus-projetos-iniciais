a = int(input('Digite o valor do Segmento A: '))
b = int(input('Digite o valor do Segmento B: '))
c = int(input('Digite o valor do Segmento C: '))
if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print('Os segmentos formam um triângulo EQUILÁTERO')
    elif a == b or a == c or b == c:
        print('Os segmentos formam um triângulo ISÓSCELES')
    else:
        print('Os segmentos formam um triângulo ESCALENO')
else:
    print('Os segmentos não formam um triângulo')