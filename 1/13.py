def fatorial(n):
    f = 1
    for i in range(1, n+1):
        f *= i

    return f


def frac(x, n):

    return (x ** n) / fatorial(n)


x = int(input("Qual o valor de x? "))
n = int(input("Qual o valor de n? "))

soma = 0

for i in range(n+1):
    soma += frac(x, i)

print("O valor da soma é", soma)