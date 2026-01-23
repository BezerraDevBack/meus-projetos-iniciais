import random
alu1 = str(input('Digite o nome do primeiro aluno: '))
alu2 = str(input('Digite o nome do segundo aluno: '))
alu3 = str(input('Digite o nome do terceiro aluno: '))
lista = [alu1, alu2, alu3]
sorte = random.choice(lista)
print(sorte)
