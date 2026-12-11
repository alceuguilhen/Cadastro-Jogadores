lista_jogadores = []
dados = {}
soma_gols = 0
qtd = int(input('Quantidade de jogadores: '))
for j in range(qtd):
    print(f'\n=== Jogador {j + 1} ===')
    dados['Nome'] = input('Nome do jogador: ')
    dados['Partidas'] = int(input('Qtd de partidas: '))
    gols = [int(input(f'Qtd de gols na partida {g + 1}: ')) for g in range(dados['Partidas'])]
    dados['Gols'] = gols
    lista_jogadores.append(dados.copy())

print('\n=========== DADOS DO JOGADOR ===========')
print('Cód ', end='')
for i in dados.keys():
    print(f'{i:<15}', end='')
print()
print('-' * 40)
for k, v in enumerate(lista_jogadores):
    print(f'{k:>3} ', end='')
    for d in v.values():
        print(f'{str(d):<15}', end='')
    print()
print('-' * 40)

while True:
    busca = int(input('\nDigite o código do jogador [999 para parar]: '))
    if busca == 999:
        break
    if busca > len(lista_jogadores):
        print(f'Não existe jogador com código {busca}.')
    else:
        print(f'\nDADOS DO JOGADOR {lista_jogadores[busca]["Nome"].upper()}')
        for i, g in enumerate(lista_jogadores[busca]["Gols"]):
            print(f'    No jogo {i + 1} fez {g} gols')
    print('-' * 40)
print('<< ENCERRADO >>')