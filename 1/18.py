notas = [10, 2, 4, 20, 18, 12, 6, 9, 13, 20, 7, 8, 15, 6]

posi = 0

for n in notas:
    if n > 9:
        posi += 1

perc = (posi * 100) / len(notas)

print(posi, perc)