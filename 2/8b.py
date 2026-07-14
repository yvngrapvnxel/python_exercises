def valor(q, j, ano):

    if q < 0 and j > 1 and j < 0 and ano < 0:
        raise ValueError("Introduza valores positivos")

    return q * ((1 + j) ** ano)


def duplicar(q, j):
 
    ano = 0
    deposito = valor(q, j, ano)
    interesse = deposito

    while interesse < deposito * 2:
        ano += 1
        interesse = valor(q, j, ano)

    return ano


print(duplicar(100, 0.03))