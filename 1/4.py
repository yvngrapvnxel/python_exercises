segs = int(input("Escreva um número de segundos: "))

dias = segs // 86400
segs %= 86400

horas = segs // 3600
segs %= 3600

mins = segs // 60
segs %= 60

print("Dias: ", dias, " Horas: ", horas, " Minutos: ", mins, " Segundos: ", segs)