import time
num = int(input("Digite um número para iniciar a contagem regressiva: "))

while 1 <= num:
    print(num)
    time.sleep(1)
    num -= 1
    
print("Atacar!!💥")
