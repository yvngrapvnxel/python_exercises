quant = float(input("Quantia em Euros: "))

quant *= 100
quant = int(quant)

lista = [5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1]
nomo = ["Notas de 50€:", "Notas de 20€:", "Notas de 10€:", "Notas de 5€:", "Moedas de 2€:", "Moedas de 1€:", "Moedas de 0,50€:", "Moedas de 0,20€:", "Moedas de 0,10€:", "Moedas de 0,05€:", "Moedas de 0,02€:", "Moedas de 0,01€:"]
resultado = []

for q in lista:
    resultado += [quant // q]
    quant %= q

for n in range(len(nomo)):
    print(nomo[n], resultado[n])
        



# print("Notas de 50:", resultado[0])
# print("Notas de 20:", resultado[1])
# print("Notas de 10:", resultado[2])
# print("Notas de 5:", resultado[3])
# print("Moedas de 2:", resultado[4])
# print("Moedas de 1:", resultado[5])
# print("Moedas de 0,50:", resultado[6])
# print("Moedas de 0,20:", resultado[7])
# print("Moedas de 0,10:", resultado[8])
# print("Moedas de 0,05:", resultado[9])
# print("Moedas de 0,02:", resultado[10])
# print("Moedas de 0,01:", resultado[11])




# nota50 = quant // 5000
# quant %= 5000

# nota20 = quant // 2000
# quant %= 2000

# nota10 = quant // 1000
# quant %= 1000

# nota5 = quant // 500
# quant %= 500

# moeda2 = quant // 200
# quant %= 200

# moeda1 = quant // 100
# quant %= 100

# moeda50 = quant // 50
# quant %= 50

# moeda20 = quant // 20
# quant %= 20

# moeda10 = quant // 10
# quant %= 10

# moeda05 = quant // 5
# quant %= 5

# moeda02 = quant // 2
# quant %= 2

# moeda01 = quant // 1
# quant %= 1