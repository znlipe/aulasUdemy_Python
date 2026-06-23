import numpy as np

# Mapa 5 x 5
mapa = np.random.randint(1,10, size=(5,5))

# Posiciona o tesouro em uma posicao aleatoria
while True:
    tesouro_linha, tesouro_coluna = np.random.randint(0,5,size=2)
    if (tesouro_linha,tesouro_coluna) != (0,0):
        break

posicao_jogador = (0,0)
pontuacao = 0

def mostrar_mapa(mapa,posicao_jogador):
    mapa_com_jogador = mapa.copy()
    linha, coluna = posicao_jogador
    mapa_com_jogador[linha,coluna] = -1 # -1 sera usado para marcar o jogador
    # Substitui o valor -1 pelo simbolo do jogador ('P') para o marcador visual
    mapa_com_jogador_str = np.char.mod('%2d',mapa_com_jogador) #Converte matriz para string
    mapa_com_jogador_str[mapa_com_jogador == '-1'] = 'P'

    print("\nMapa Atual:")
    for linha in mapa_com_jogador_str:
        print(" ".join(linha))

# Fluxo principal
while True:
    mostrar_mapa(mapa,posicao_jogador)
    direcao = input("Informe a direcao que deseja mover: (cima,baixo,esquerda,direita)").strip().lower()

    movimentos = {
        "cima":(-1,0),
        "baixo": (1,0),
        "esquerda": (0,-1),
        "direita": (0,1),
        "c": (-1, 0),
        "b": (1, 0),
        "e": (0, -1),
        "d": (0, 1),
        "w": (-1, 0),
        "s": (1, 0),
        "a": (0, -1),
    }

    if direcao in movimentos:
        nova_posicao = (posicao_jogador[0] + movimentos[direcao][0], posicao_jogador[1] + movimentos[direcao][1])
    else:
        print("direcao errada")

    # Verifica se a nova posicao == valida
    if not (0 <= nova_posicao[0] < mapa.shape[0] and 0 <= nova_posicao[1] < mapa.shape[1]):
        print("movimento fora dos limites")
        continue

    posicao_jogador = nova_posicao
    pontuacao += 1

    if posicao_jogador == (tesouro_linha, tesouro_coluna):
        mostrar_mapa(mapa,posicao_jogador)
        print("\n\n=================Parabens, voce encontrou o tesouro===============")
        print(f"Pontuacao Final: {pontuacao}")
        print(f"O tesouro estava na posicao: {tesouro_linha, tesouro_coluna}")
        break