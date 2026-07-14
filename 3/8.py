def filtra_pares(x):
     
    lista = []

    for n in x:        
        if n % 2 == 0:
            lista.append(n)
        
    return lista

print(filtra_pares((2, 5, 6, 7, 9, 2, 8, 8)))