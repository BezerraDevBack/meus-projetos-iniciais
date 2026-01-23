import math
receita = int(1800)
despesa = []
print("=== Controle de Despesas ===")
while True:
    nome = input("Digite o nome da despesa: ".strip())
    valor = float(input("Digite o valor da despesa: "))
    despesa.append({"nome": nome, "valor": valor})
    print(f"Despesa adicionada: {nome} - R$ {valor:.2f}")
    print("Despesas atuais:")

    continuar = input("Deseja adicionar mais uma despesa? (s/n): ").strip().lower()
    if continuar != 's':
        break

print("\n=== Lista de Despesas ===")
total = 0
for despesa in despesa:
    print(f"{despesa['nome']} - R$ {despesa['valor']:.2f}")
    total += despesa['valor']

print(f"\nTotal de despesas: R$ {total:.2f}")

saldo = receita - total
print('Saldo: R$ {:.2f}'.format(saldo))
print('Total de despesas: R$ {:.2f}'.format(total))
