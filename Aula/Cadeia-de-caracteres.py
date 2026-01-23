'''Manipulacao de texto'''
#Manipulação de texto em Python
#Em Python, texto é representado por strings (cadeias de caracteres). Strings são muito usadas para guardar nomes, frases, ou qualquer tipo de texto.
#
# Criando uma string
#
# texto = "Olá, mundo!"
# Operações básicas com strings
# Imprimir texto
#
#
# print(texto)
# Concatenar (juntar) strings
#
#
# nome = "Maria"
# saudacao = "Olá, " + nome + "!"
# print(saudacao)  # Saída: Olá, Maria!
# Repetir uma string
#
#
# risada = "ha" * 3
# print(risada)  # Saída: hahaha
# Acessar caracteres da string
# Strings são sequências, então você pode acessar letras pelo índice (posição):
#
#
# palavra = "Python"
# print(palavra[0])  # Saída: P (primeira letra)
# print(palavra[-1]) # Saída: n (última letra)
# Fatiar strings (slicing)
# Pegar partes da string usando fatias:
#
#
# texto = "Programação"
# print(texto[0:5])  # Saída: Progr (do índice 0 até 4)
# print(texto[5:])   # Saída: amação (do índice 5 até o fim)
# print(texto[:5])   # Saída: Progr (do começo até o índice 4)
# Métodos úteis para manipular texto
# Python oferece vários métodos para strings. Alguns dos mais comuns:
#
# lower() — transforma tudo em minúsculas
# "Texto".lower() → "texto"
#
# upper() — transforma tudo em maiúsculas
# "Texto".upper() → "TEXTO"
#
# strip() — remove espaços no começo e no fim
# " oi ".strip() → "oi"
#
# replace(old, new) — substitui parte do texto
# "banana".replace("na", "da") → "badada"
#
# split(separador) — divide a string em partes (lista)
# "a,b,c".split(",") → ["a", "b", "c"]
#
# join(lista) — junta uma lista de strings em uma só
# "-".join(["a", "b", "c"]) → "a-b-c"
#
# Exemplo completo
#
# frase = "  Python é legal!  "
#
# # Tirar espaços
# frase = frase.strip()
#
# # Colocar em maiúsculas
# frase_maiuscula = frase.upper()
#
# # Substituir palavra
# frase_nova = frase_maiuscula.replace("LEGAL", "INCRÍVEL")
#
# print(frase_nova)  # Saída: PYTHON É INCRÍVEL!
#
# . Fatiamento de String (Slicing)
# Permite pegar pedaços da string.
#
#
# texto = "Python"
# print(texto[0:3])  # Saída: 'Pyt' (do índice 0 até 2)
# print(texto[3:])   # Saída: 'hon' (do índice 3 até o fim)
# print(texto[:4])   # Saída: 'Pyth' (do começo até o índice 3)
# print(texto[-3:])  # Saída: 'hon' (últimos 3 caracteres)
# 2. Análise
# len()
# Retorna o tamanho da string (quantidade de caracteres).
#
#
# print(len("Python"))  # Saída: 6
# count()
# Conta quantas vezes um caractere ou substring aparece.
#
#
# texto = "banana"
# print(texto.count("a"))  # Saída: 3
# find()
# Encontra a posição da primeira ocorrência de uma substring. Retorna -1 se não encontrar.
#
#
# texto = "banana"
# print(texto.find("na"))  # Saída: 2
# print(texto.find("z"))   # Saída: -1
# 3. Transformações
# replace()
# Substitui uma parte do texto por outra.
#
#
# texto = "banana"
# print(texto.replace("na", "xx"))  # Saída: 'baxxaxx'
# upper()
# Transforma toda a string em maiúsculas.
#
#
# print("Python".upper())  # Saída: 'PYTHON'
# lower()
# Transforma toda a string em minúsculas.
#
#
# print("Python".lower())  # Saída: 'python'
# capitalize()
# Deixa a primeira letra maiúscula e o resto minúsculo.
#
#
# print("python".capitalize())  # Saída: 'Python'
# title()
# Deixa a primeira letra de cada palavra maiúscula.
#
#
# print("python é legal".title())  # Saída: 'Python É Legal'
# strip()
# Remove espaços do início e do fim da string.
#
#
# texto = "  olá  "
# print(texto.strip())  # Saída: 'olá'
# 4. Junção com join()
# Une elementos de uma lista em uma string, usando um separador.
#
#
# lista = ["Python", "é", "legal"]
# print(" ".join(lista))  # Saída: 'Python é legal'
#
# print("-".join(["a", "b", "c"]))  # Saída: 'a-b-c'
#