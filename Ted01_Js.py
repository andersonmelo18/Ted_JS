alturas = []
generos = []
nomes = []
contador_feminino = 0

for i in range(1, 16):
    candidato = input(f'Digite o nome do candidato {i}: ')
    nomes.append(candidato)

    genero = input(f'Digite o "gênero" (M) ou (F) {i}: ').strip().upper()
    while genero not in ['M', 'F']:
        print("Gênero inválido. Por favor, digite 'M' ou 'F'.")
        genero = input(f'Digite o "gênero" (M) ou (F) {i}: ').strip().upper()
    generos.append(genero)

    while True:
        try:
            altura = float(input(f'Digite a altura do candidato {i}: '))
            if altura <= 0:
                print("A altura deve ser um número positivo. Tente novamente.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Por favor, insira um número válido para a altura.")
    alturas.append(altura)

    if genero == 'F':
        contador_feminino += 1

media_altura = sum(alturas) / len(alturas)
print(f'A média das alturas é {media_altura:.2f} metros.')

maior_numero = max(alturas)
indice_maior = alturas.index(maior_numero)
nome_mais_alto = nomes[indice_maior]

print(f"{nome_mais_alto} é a pessoa mais alta do grupo com {maior_numero:.2f} metros de altura.")

print(f'O número de candidatas do gênero feminino cadastradas é: {contador_feminino}')