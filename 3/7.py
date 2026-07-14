def numerosfodidoes(x):

    x = str(x)
    
    lista = []

    for i in x:
        n = int(i)
        
        if n % 2 == 0:
            n += 2
            if n == 10:
                n = 0
        
        if n % 2 != 0:
            n -= 2
            if n == -1:
                n = 9

        lista.append(n)
        
    return lista

print(numerosfodidoes(1234567890))