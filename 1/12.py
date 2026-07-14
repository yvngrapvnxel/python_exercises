print("Escreva um número inteiro positivo")
numeros = input("")

lista = ""

for i in range(len(numeros)):
    lista = numeros[i] + lista


# for numero in reversed(numeros):
#     lista += str(numero)
        
print("O número invertido é", lista)