km = float(input('Quantos KM foram rodados? '))
dias = int(input('Quantos dias foram usados? '))
car = 60 * dias
k = 0.15 * km
tt = (car + k)
print(' {} dias e {} KMs rodados\n fica um total de R${:.2f} por {} dias usados\n e R${:.2f} por {}KMs rodados\n um total de: R${:.2f} '.format(dias, km, car, dias, k, km, tt ))
