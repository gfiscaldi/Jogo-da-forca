from random import choice

titulo = 'JOGO DA FORCA'
print('===' * 20)
print(f'{titulo:^60}')
print('===' * 20)

lista = [
    'pedra', 'papel', 'tesoura', 'banana', 'elefante',
    'casa', 'faca', 'moto', 'carro', 'barco',
]
palavra = choice(lista)
underscores = ['_'] * len(palavra)
vidas = 6
letras_tentadas = []
letras_erradas = []

while vidas > 0 and '_' in underscores:
    print()
    print(' '.join(underscores))
    print(f'Vidas restantes: {vidas}')
    print(f'Letras erradas: {letras_erradas}')
    nome = input('Escolha uma letra: ').strip().lower()

    if nome in letras_tentadas:
        print('Você já tentou essa letra!')
        continue

    letras_tentadas.append(nome)
    acertou = False

    for i in range(len(palavra)):
        if palavra[i] == nome:
            underscores[i] = nome
            acertou = True

    if acertou:
        print('Você acertou!')
    else:
        vidas -= 1
        letras_erradas.append(nome)
        print('Essa letra não existe!')

if '_' not in underscores:
    print()
    print('PARABÉNS! VOCÊ GANHOU!!!!')
else:
    print()
    print('FIM DE JOGO!')
    print(f'A palavra era: {palavra}')
