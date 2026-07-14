print("Escreva um ano para eu dizer se é bissexto: ")

ano = int(input("Ano -> "))

if (ano % 4 == 0) and (ano % 100 != 0) or (ano % 400 == 0):
    print("O ano", ano, "é bissexto.")
else:
    print("O ano", ano, "não é bissexto.")