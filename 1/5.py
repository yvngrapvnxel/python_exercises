from math import sqrt

lista = [1, 2, 3, 4, 5]


def getmedia(numeros):

    total = 0

    for numero in numeros:
        total += numero

    media = total // len(numeros)

    return media


def getdesvio(numeros):

    total = 0

    for numero in numeros:
        a = numero - getmedia(numeros)
        total += a * a

    total /= 4

    desvio = sqrt(total)

    return desvio


print("Números: ", lista)
print("Média: ", getmedia(lista))
print("Desvio padrão: ", getdesvio(lista))