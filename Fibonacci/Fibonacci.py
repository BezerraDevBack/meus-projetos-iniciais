print ("Sequencia de Fibonacci")
n = int(input("Quantos termos da sequencia de Fibonacci voce quer ver? "))
a, b = 0, 1
for _ in range(n):
    print(a, end=' ')
    a, b = b, a + b
print("\nSequencia finalizada!")
