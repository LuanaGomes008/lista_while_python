horas = int(input("Digite a quantidade de horas: "))

producao = 0
qt_horas = 1

while qt_horas <= horas:
    pecas = int(input("Digite a quantidade de peças produzidas em uma hora: "))
    producao += pecas
    qt_horas += 1

if qt_horas > 0:
    media_producao = producao / horas
else:
    media_producao = 0

print(f"Produção total: {producao} peças.")
print(f"Produção média por hora: {media_producao:.2f} peças/hora.")