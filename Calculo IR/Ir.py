print ("Qual seu salário bruto mensal?")
salario_bruto = float(input())
print ("Quantos dependentes você tem?")
dependentes = int(input())
dependentes = dependentes * 189.59
print ("Recebe pensao alimentícia? (s/n)")
pensao = input().strip().lower()
if pensao == 's':
    print ("Qual o valor da pensão alimentícia?")
    pensao_alimenticia = float(input())
else:
    pensao_alimenticia = 0.0
# Cálculo do INSS
if salario_bruto <= 1518.00:
    inss = 0.0
elif salario_bruto >= 1518.01 and salario_bruto <= 2793.88:
    inss = salario_bruto * 0.09
elif salario_bruto >= 2793.89 and salario_bruto <= 4190.83:
    inss = salario_bruto * 0.12
elif salario_bruto >= 4190.84 and salario_bruto <= 8157.41:
    inss = salario_bruto * 0.14
else:
    inss = 0.0
# Cálculo de base de salario
base_sal = salario_bruto - inss - dependentes - pensao_alimenticia
print ("Sua base de salario e:", base_sal)
# Cálculo do IR
ir = base_sal
if base_sal <= 2112.00:
    print ("Isento de IR")
elif base_sal >= 2112.01 and base_sal <= 2826.65:
        ir = base_sal * 0.075 - 158.40
        print (f"Seu Imposto de Renda é: R${ir:.2f}")
        print (f"Voce deve pagar:R${ir:.2f} de Imposto de Renda")
elif base_sal >= 2826.66 and base_sal <= 3751.05:
        ir = base_sal * 0.15 - 370.40
        print (f"Seu Imposto de Renda é: R${ir:.2f}")
        print (f"Voce deve pagar:R${ir:.2f} de Imposto de Renda")
elif base_sal >= 3751.06 and base_sal <= 4664.68:
        ir = base_sal * 0.225 - 651.73
        print (f"Seu Imposto de Renda é: R${ir:.2f}")
        print (f"Voce deve pagar:R${ir:.2f} de Imposto de Renda")
else:
        base_sal > 4664.68
        ir = base_sal * 0.275 - 884.96
        print (f"Seu Imposto de Renda é: R${ir:.2f}")
        print (f"Voce deve pagar:R${ir:.2f} de Imposto de Renda")
