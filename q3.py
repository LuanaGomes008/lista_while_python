num = int(input("Digite um número inteiro: "))
print(f"A tabuada do {num} é:")

cont = 0
while cont <= 10:
    result = num * cont
    print(f"{num} x {cont} = {result}")
    cont += 1

