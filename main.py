import time
import chess

from captura import capturar_tela
from engine import calcular_jogada
from movimentos import mapear_movimento
from controle import tocar
from reconhecimento import TabuleiroNaoEncontrado

from identificar_pecas import (
    carregar_templates,
    identificar_tabuleiro
)

from conversor_fen import converter_fen
from rastreamento import identificar_movimento


# CONFIGURACOES

PROFUNDIDADE = 18
INTERVALO = 0.5
TEMPO_INICIO = 60
TEMPO_RESPOSTA = 60
TEMPO_CONFIRMACAO = 15
INTERVALO_TOQUE = 0.4


def ler_matriz(templates):

    imagem = capturar_tela()

    return identificar_tabuleiro(
        imagem,
        templates
    )


def normalizar(matriz, cor):

    if cor == chess.BLACK:

        return [
            linha[::-1]
            for linha in matriz[::-1]
        ]

    return matriz


def ler_fen(templates, cor):

    matriz = ler_matriz(templates)

    return converter_fen(
        normalizar(matriz, cor)
    )


def aguardar_posicao(
    leitura,
    validar,
    limite
):

    inicio = time.monotonic()

    anterior = None
    repeticoes = 0

    while time.monotonic() - inicio < limite:

        try:

            valor = leitura()
            resultado = validar(valor)

        except TabuleiroNaoEncontrado:

            anterior = None
            repeticoes = 0

            time.sleep(INTERVALO)
            continue

        if resultado is not None:

            if valor == anterior:

                repeticoes += 1

            else:

                repeticoes = 1

            if repeticoes >= 2:

                return resultado

        else:

            repeticoes = 0

        anterior = valor

        time.sleep(INTERVALO)

    return None


def detectar_inicio(templates):

    inicial = chess.Board()

    def verificar(matriz):

        for cor in (
            chess.WHITE,
            chess.BLACK
        ):

            fen = converter_fen(
                normalizar(matriz, cor)
            )

            if fen == inicial.board_fen():

                return cor, inicial.copy()

            if cor == chess.BLACK:

                movimento = identificar_movimento(
                    inicial,
                    fen
                )

                if movimento is not None:

                    tabuleiro = inicial.copy()
                    tabuleiro.push(movimento)

                    return cor, tabuleiro

        return None

    return aguardar_posicao(
        lambda: ler_matriz(templates),
        verificar,
        TEMPO_INICIO
    )


def escolher_cor(mensagem):

    while True:

        opcao = input(
            mensagem
        ).strip().lower()

        if opcao == "b":

            return chess.WHITE

        if opcao == "p":

            return chess.BLACK

        print("Digite b ou p.")


def retomar_partida(templates):

    print("\nRETOMAR PARTIDA")
    print("=" * 50)

    cor = escolher_cor(
        "Suas pecas (b/p): "
    )

    vez = escolher_cor(
        "De quem e a vez? (b/p): "
    )

    # CONFIGURACOES AUTOMATICAS

    roque = "-"
    en_passant = "-"

    turno = "w" if vez else "b"

    def verificar(posicao):

        fen = (
            f"{posicao} "
            f"{turno} "
            f"{roque} "
            f"{en_passant} 0 1"
        )

        try:

            tabuleiro = chess.Board(fen)

        except ValueError:

            return None

        if not tabuleiro.is_valid():

            return None

        return tabuleiro

    print("\nReconhecendo partida atual...")

    tabuleiro = aguardar_posicao(
        lambda: ler_fen(templates, cor),
        verificar,
        TEMPO_INICIO
    )

    if tabuleiro is None:

        raise RuntimeError(
            "Posicao atual nao reconhecida "
            "ou invalida."
        )

    exibir_tabuleiro(
        tabuleiro,
        cor
    )

    confirmar = input(
        "Tabuleiro reconhecido corretamente? (s/n): "
    ).strip().lower()

    if confirmar != "s":

        raise RuntimeError(
            "Posicao rejeitada pelo usuario."
        )

    return cor, tabuleiro


def exibir_tabuleiro(
    tabuleiro,
    cor
):

    print("\n" + "=" * 50)

    print(tabuleiro)

    print("\nFEN:", tabuleiro.fen())

    print(
        "Sua cor:",
        "Brancas" if cor else "Pretas"
    )

    print(
        "Vez:",
        "Voce" if tabuleiro.turn == cor
        else "Adversario"
    )

    print("=" * 50)


def executar_jogada(
    jogada,
    cor
):

    origem, destino = mapear_movimento(
        jogada,
        cor
    )

    print("Origem:", origem)
    print("Destino:", destino)

    tocar(*origem)

    time.sleep(INTERVALO_TOQUE)

    tocar(*destino)


def confirmar_jogada(
    tabuleiro,
    jogada,
    templates,
    cor
):

    esperado = tabuleiro.copy()
    esperado.push(jogada)

    def verificar(fen):

        if fen == esperado.board_fen():

            return esperado.copy()

        resposta = identificar_movimento(
            esperado,
            fen
        )

        if resposta is not None:

            atualizado = esperado.copy()
            atualizado.push(resposta)

            return atualizado

        return None

    return aguardar_posicao(
        lambda: ler_fen(templates, cor),
        verificar,
        TEMPO_CONFIRMACAO
    )


def aguardar_adversario(
    tabuleiro,
    templates,
    cor
):

    print("\nAguardando adversario...")

    def verificar(fen):

        if fen == tabuleiro.board_fen():

            return None

        return identificar_movimento(
            tabuleiro,
            fen
        )

    movimento = aguardar_posicao(
        lambda: ler_fen(templates, cor),
        verificar,
        TEMPO_RESPOSTA
    )

    if movimento is None:

        raise RuntimeError(
            "Tempo limite de resposta atingido."
        )

    print(
        "Movimento do adversario:",
        tabuleiro.san(movimento)
    )

    tabuleiro.push(movimento)


def main():

    print("=" * 50)
    print("CHESS BOT - MODO AUTOMATICO")
    print("=" * 50)

    print(
        "\nUtilize somente em ambiente "
        "de treino autorizado."
    )

    confirmar = input(
        "Confirmar inicio do teste? (s/n): "
    )

    if confirmar.lower().strip() != "s":

        return

    try:

        templates = carregar_templates()

        print("Templates:", len(templates))

        print("\nEscolha o modo:")
        print("1 - Nova partida")
        print("2 - Retomar partida")

        modo = input(
            "Opcao: "
        ).strip()

        if modo == "1":

            print(
                "\nAguardando inicio da partida..."
            )

            inicio = detectar_inicio(
                templates
            )

        elif modo == "2":

            inicio = retomar_partida(
                templates
            )

        else:

            raise RuntimeError(
                "Opcao invalida."
            )

        if inicio is None:

            raise RuntimeError(
                "Posicao inicial nao reconhecida."
            )

        cor, tabuleiro = inicio

        print(
            "\nCor identificada:",
            "BRANCAS" if cor else "PRETAS"
        )

        while not tabuleiro.is_game_over():

            exibir_tabuleiro(
                tabuleiro,
                cor
            )

            if tabuleiro.turn != cor:

                aguardar_adversario(
                    tabuleiro,
                    templates,
                    cor
                )

                continue

            print("\nCalculando jogada...")

            jogada = calcular_jogada(
                tabuleiro,
                profundidade=PROFUNDIDADE
            )

            if jogada not in tabuleiro.legal_moves:

                raise RuntimeError(
                    "Jogada invalida."
                )

            if jogada.promotion:

                raise RuntimeError(
                    "Promocao requer tratamento manual."
                )

            print(
                "Jogada calculada:",
                jogada.uci()
            )

            print(
                "Notacao:",
                tabuleiro.san(jogada)
            )

            print("Validando posicao...")

            posicao_valida = aguardar_posicao(
                lambda: ler_fen(templates, cor),
                lambda fen: True
                if fen == tabuleiro.board_fen()
                else None,
                TEMPO_CONFIRMACAO
            )

            if posicao_valida is None:

                raise RuntimeError(
                    "Perda de sincronizacao."
                )

            print("Executando jogada...")

            executar_jogada(
                jogada,
                cor
            )

            atualizado = confirmar_jogada(
                tabuleiro,
                jogada,
                templates,
                cor
            )

            if atualizado is None:

                raise RuntimeError(
                    "Nao foi possivel confirmar "
                    "a jogada executada."
                )

            tabuleiro = atualizado

            print("Jogada confirmada!")

        print("\n" + "=" * 50)
        print("PARTIDA ENCERRADA")
        print("=" * 50)

        print(
            "Resultado:",
            tabuleiro.result()
        )

        print(
            "Motivo:",
            tabuleiro.outcome()
        )

    except KeyboardInterrupt:

        print("\nPrograma interrompido.")

    except Exception as erro:

        print("\nERRO:", erro)

    finally:

        print("\nMonitoramento finalizado.")


if __name__ == "__main__":

    main()