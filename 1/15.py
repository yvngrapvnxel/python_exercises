numeros = int(input("Dígitos: "))

soma = 0

for n in str(numeros):
    soma += int(n)

print("A soma dos seus dígitos é:", soma)