while True:
    print("Escreva um número de segundos (número negativo para terminar)")
    segs = int(input(""))
    dias = segs / 86400
    
    if segs >= 0:
        print("O número de dias correspondente é:", dias)
    else:
        break