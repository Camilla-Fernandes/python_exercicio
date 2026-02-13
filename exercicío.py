alturas = []
alturas_masculino = []
contador_feminino = 0

for i in range(15):
    altura = float(input("Digite a altura da pessoa {} em metros: ".format(i + 1)))
    genero = input("Digite o gênero (M/F): ").strip().upper()

    alturas.append(altura)

    if genero == "M":
        alturas_masculino.append(altura)
    elif genero == "F":
        contador_feminino += 1

maior = max(alturas)
menor = min(alturas)

if len(alturas_masculino) > 0:
    media = sum(alturas_masculino) / len(alturas_masculino)
else:
    media = 0

print("Maior altura:", maior)
print("Menor altura:", menor)
print("Média de altura dos homens:", media)
print("Número de mulheres:", contador_feminino)
