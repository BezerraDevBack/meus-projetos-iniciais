import math
num = float(input('Digite o valor de um angulo: '))
radiano = math.radians(num)
cos = math.cos(radiano)
sen = math.sin(radiano)
tan = math.tan(radiano)
print('O angulo {}, possui:\n'
      'Cosseno: {:.2f}\n'
      'Seno: {:.2f}\n'
      'Tangente: {:.2f}'.format(num, cos, sen, tan))