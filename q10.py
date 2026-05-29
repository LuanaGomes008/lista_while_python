orcamento = float(input("Digite um orçamento máximo: "))

gastos = 0
while True:
    gasto_atual = float(input("Digite o gasto mensal: "))

    if gasto_atual<0:
        break

    gastos += gasto_atual

    if gastos > orcamento:
        print("Orçamento estourado!")
        break

sobra = orcamento - gastos

print(f"Total gasto: R${gastos:.2f}\nSobrou: R${sobra:.2f}")
