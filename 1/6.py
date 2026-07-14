numeros = [-2, -100, -45]

maior = numeros[0]

for numero in numeros:
   if maior <= numero:
      maior = numero

print("Números: ", numeros)
print("O maior número da lista é ", maior)