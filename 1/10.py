lista = []

while True:
    print("Escreva um dígito (-1 para terminar)")
    digito = int(input(""))
        
    if digito == -1:
        break

    lista.append(digito)

string = ""

for digito in lista:
    string += str(digito)

print("O número é:", string)