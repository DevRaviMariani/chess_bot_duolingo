import chess
import chess.engine

from config import STOCKFISH_PATH


def calcular_jogada(tabuleiro, profundidade=18):

    with chess.engine.SimpleEngine.popen_uci(
        str(STOCKFISH_PATH)
    ) as engine:

        resultado = engine.play(
            tabuleiro,
            chess.engine.Limit(
                depth=profundidade
            )
        )

        return resultado.move


if __name__ == "__main__":

    tabuleiro = chess.Board()

    print(tabuleiro)

    jogada = calcular_jogada(tabuleiro)

    print("Melhor jogada:", jogada)
    print("Notação:", tabuleiro.san(jogada))