import chess

from captura import capturar_tela
from identificar_pecas import (
    carregar_templates,
    identificar_tabuleiro
)


def converter_fen(tabuleiro):

    linhas = []

    for linha in tabuleiro:

        fen_linha = ""
        vazios = 0

        for peca in linha:

            if peca == ".":
                vazios += 1

            else:

                if vazios > 0:
                    fen_linha += str(vazios)
                    vazios = 0

                fen_linha += peca

        if vazios > 0:
            fen_linha += str(vazios)

        linhas.append(fen_linha)

    return "/".join(linhas)


if __name__ == "__main__":

    templates = carregar_templates()

    imagem = capturar_tela()

    matriz = identificar_tabuleiro(
        imagem,
        templates
    )

    fen_pecas = converter_fen(matriz)

    print("FEN das peças:")
    print(fen_pecas)

    if fen_pecas == chess.Board().board_fen():

        tabuleiro = chess.Board()

        print("\nPosição inicial reconhecida!")
        print("\nFEN completo:")
        print(tabuleiro.fen())
        print("\nPosição válida:", tabuleiro.is_valid())

    else:

        print("\nPosição diferente da inicial.")
        print("Necessário recuperar o histórico de movimentos.")