def explode(x):

    if isinstance(x, int) == False:
        raise ValueError("explode: argumento não inteiro")

    lista = []

    while x > 0:
        lista = [x % 10] + lista
        x //= 10
    
    return lista


print(explode(2.1))