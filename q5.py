num = int(input("Digite um número inteiro: "))

soma = 0
while num != 0:
    soma += num
    num = int(input("Deseja adicionar outro número? Se não, digite 0 para encerrar: "))

print (soma)