from captura import capturar_tela
from identificar_pecas import identificar_tabuleiro
from conversor_fen import converter_fen


def verificar_posicao(tabuleiro, templates, cor_jogador):

    imagem = capturar_tela()

    matriz = identificar_tabuleiro(
        imagem,
        templates
    )

    if not cor_jogador:
        matriz = [
            linha[::-1]
            for linha in matriz[::-1]
        ]

    fen_detectado = converter_fen(matriz)
    fen_esperado = tabuleiro.board_fen()

    return fen_detectado == fen_esperado