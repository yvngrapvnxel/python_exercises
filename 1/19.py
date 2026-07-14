print("Escreva um número inteiro")
numero = input("-> ")

zero = 0

for i in range(len(numero) - 1):
    if int(numero[i]) == 0 and int(numero[i + 1]) == 0:
        zero += 1

if zero > 1:
    print("O número tem", zero, "vezes dois zeros seguidos")
elif zero == 1: 
    print("O número tem", zero, "vez dois zeros seguidos")
else:
    print("O número não tem zeros seguidos.")