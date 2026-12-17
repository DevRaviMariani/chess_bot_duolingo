import chess

from reconhecimento import obter_geometria


def casa_para_coordenadas(
    casa,
    cor_jogador
):

    board_x, board_y, board_size = (
        obter_geometria()
    )

    square_size = board_size // 8

    if isinstance(casa, str):

        casa = chess.parse_square(casa)

    coluna = chess.square_file(casa)
    linha = chess.square_rank(casa)

    if cor_jogador == chess.WHITE:

        coluna_visual = coluna
        linha_visual = 7 - linha

    else:

        coluna_visual = 7 - coluna
        linha_visual = linha

    x = (
        board_x
        + coluna_visual * square_size
        + square_size // 2
    )

    y = (
        board_y
        + linha_visual * square_size
        + square_size // 2
    )

    return int(x), int(y)


def mapear_movimento(
    jogada,
    cor_jogador
):

    if isinstance(jogada, str):

        jogada = chess.Move.from_uci(
            jogada
        )

    origem = casa_para_coordenadas(
        jogada.from_square,
        cor_jogador
    )

    destino = casa_para_coordenadas(
        jogada.to_square,
        cor_jogador
    )

    return origem, destino


if __name__ == "__main__":

    print("Geometria:", obter_geometria())

    testes = [
        ("e2e4", chess.WHITE),
        ("g1f3", chess.WHITE),
        ("e7e5", chess.BLACK),
        ("g8f6", chess.BLACK)
    ]

    for jogada, cor in testes:

        origem, destino = mapear_movimento(
            jogada,
            cor
        )

        print("\nJogada:", jogada)
        print("Origem:", origem)
        print("Destino:", destino)