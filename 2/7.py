def dias_mes(m):
    meses = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
    dias = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    for i in range(len(meses)):
        if m == meses[i]:
            return dias[i]
        
    raise ValueError("Introduza uma cadeia de caracteres válida (3 primeiras letras do mês)")


print(dias_mes("j"))
# print(dias_mes("fev"))
# print(dias_mes("mar"))
# print(dias_mes("abr"))
# print(dias_mes("mai"))
# print(dias_mes("jun"))
# print(dias_mes("jul"))
# print(dias_mes("ago"))
# print(dias_mes("set"))
# print(dias_mes("out"))
# print(dias_mes("nov"))
# print(dias_mes("dez"))