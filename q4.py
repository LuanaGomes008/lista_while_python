idade = int(input("Digite sua idade: "))

while idade < 0 or idade > 150:
    print("Erro: digite uma idade válida!")
    idade = int(input("Digite sua idade: "))

print(f"Sua idade é de: {idade} anos!")