string = ""

for n in range(1, 10):
    string += str(n)
    resultado = int(string) * 8 + n
    print(string, "x", 8, "+", n, "=", resultado)