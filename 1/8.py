horas = int(input("Horas trabalhadas esta semana: "))
salario = float(input("O seu salário/hora: "))

if horas <= 40:
    salario *= horas
else:
    extra = horas - 40
    salario = (salario * 40) + (extra * salario * 2)

print("O salário a receber esta semana é", salario, "€")