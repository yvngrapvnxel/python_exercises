def area_circulo(r):
    area = 3.14 * (r ** 2)
    return area

def area_coroa(r1, r2):
    if r1 > r2:
        raise ValueError("r1 não pode ser maior que r2")
    areas = area_circulo(r1) + area_circulo(r2)
    return areas

print(area_coroa(21, 12))