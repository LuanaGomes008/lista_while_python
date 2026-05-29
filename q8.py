inicio = int(input("Digite um número: "))
fim = int(input("Digite outro número: "))

while inicio <= fim:
    if inicio % 2 == 0:
        print(inicio)
    inicio += 1