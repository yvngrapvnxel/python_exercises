def implode(lista):

    numero = ""

    for i in lista:
        if isinstance(i, int) == False:
            raise ValueError("implode: argumento não inteiro")
        numero += str(i)
    
    
    return int(numero)


print(implode((3, 4, 0, 0, 4)))