lista_compras = []
while True:
    item = str(input('Digite o nome do item que deseja adicionar na lista de compras: ')).strip().lower()
    lista_compras.append(item)
    if item == 'fim':
        break
print('\n=== Lista de Compras ===')
for item in lista_compras:
    print(f'- {item}')