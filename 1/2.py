kms = float(input("Distância percorrida em Kms: "))
mins = int(input("Tempo necessário em minutos: "))

horas = mins / 60
metros = kms * 1000
segundos = mins * 60

mediakmh = kms / horas

mediams = metros / segundos

print("Velocidade média em km/h: ", mediakmh, " km/h")
print("Velocidade média em m/s: ", mediams, " m/s")