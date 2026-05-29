num = int(input("Digite um número inteiro: "))

cont = 1
soma = 0
while cont <= num:
    soma += cont
    cont += 1
    
print(f"A soma é: {soma}")