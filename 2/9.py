def floor(x):
    return int(x)

def dias_da_semana(q, m, ano):

    if m == 1 or m == 2:
        m += 12
        ano -= 1

    k = ano % 100

    j = floor(ano / 100)

    dias = ["Sábado", "Domingo", "Segunda", "Terça", "Quarta", "Quinta", "Sexta"]

    h = ((q + floor((13 * (m + 1)) / 5) + k + floor(k / 4) + floor(j / 4) - (2 * j)) % 7)
    
    return dias[h]


print(dias_da_semana(18, 1, 2014))