import chess


def identificar_movimento(tabuleiro, novo_fen):

    candidatos = []

    for movimento in tabuleiro.legal_moves:

        simulacao = tabuleiro.copy()
        simulacao.push(movimento)

        if simulacao.board_fen() == novo_fen:
            candidatos.append(movimento)

    if len(candidatos) == 1:
        return candidatos[0]

    return None


def identificar_dois_movimentos(tabuleiro, novo_fen):

    candidatos = []

    for primeiro in tabuleiro.legal_moves:

        simulacao = tabuleiro.copy()
        simulacao.push(primeiro)

        for segundo in simulacao.legal_moves:

            segunda_simulacao = simulacao.copy()
            segunda_simulacao.push(segundo)

            if segunda_simulacao.board_fen() == novo_fen:
                candidatos.append((primeiro, segundo))

    if len(candidatos) == 1:
        return candidatos[0]

    return None