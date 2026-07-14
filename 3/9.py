def amigas(x, y):

    diferente = 0

    if len(x) == len(y):
        for i in range(len(x)):
            if x[i] != y[i]:
                print(i, x[i], y[i])
                diferente += 1

    return (diferente * 100) / len(x) <= 10

print(amigas("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaag"))