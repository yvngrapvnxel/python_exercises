print("Escreva um número inteiro")
numeros = input("")

lista = []

for numero in numeros:
    if int(numero) % 2 != 0:
        lista.append(numero)

string = ""

for numero in lista:
    string += str(numero)

print("Resultado:", string)