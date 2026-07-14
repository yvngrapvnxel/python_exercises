print("Escreva um número")
numeros = input("->")

lista = ""

for i in range(len(numeros)):
    lista = numeros[i] + lista

numeros += lista

print(numeros)