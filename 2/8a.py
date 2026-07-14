def valor(q, j, n):

    if q < 0 and j > 1 and j < 0 and n < 0:
        raise ValueError("Introduza valores positivos")

    return q * ((1 + j) ** n)

print(valor(100, 0.03, 4))