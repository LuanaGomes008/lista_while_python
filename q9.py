operacao = int(input("Digite 1 para somar;\nDigite 2 para subtrair;\nDigite 3 para sair: "))

while operacao != 3:
    num1 = int(input("Digite um número: "))
    num2 = int(input("Digite outro número: "))

    if operacao == 1:
        soma = num1+num2
        print(f"O resultado é: {soma}")
    elif operacao == 2:
        subt = num1-num2
        print(f"O resultado é: {subt}")    
    operacao = int(input("Digite 1 para somar;\nDigite 2 para subtrair;\nDigite 3 para sair: "))

print("Programa encerrado!")