import cv2
import numpy as np

from captura import capturar_tela

from config import (
    BOARD_X,
    BOARD_Y,
    BOARD_SIZE,
    SQUARE_SIZE,
    SCREENSHOTS_DIR
)


GEOMETRIA_ATUAL = None


class TabuleiroNaoEncontrado(RuntimeError):
    pass


def localizar_tabuleiro(imagem):

    altura, largura = imagem.shape[:2]

    x = BOARD_X
    tamanho = BOARD_SIZE
    casa = SQUARE_SIZE

    if x + tamanho > largura:
        raise TabuleiroNaoEncontrado(
            "Resolucao de tela incompatível."
        )

    minimo = max(0, BOARD_Y - 300)

    maximo = min(
        altura - tamanho,
        BOARD_Y + 300
    )

    if maximo < minimo:
        raise TabuleiroNaoEncontrado(
            "Area de busca invalida."
        )

    posicoes = []

    for coluna in range(8):

        posicoes.append(
            x + coluna * casa + 10
        )

        posicoes.append(
            x + (coluna + 1) * casa - 11
        )

    recorte = imagem[
        :,
        posicoes
    ].astype(np.float32)

    diferenca = np.linalg.norm(
        recorte[2:] - recorte[:-2],
        axis=2
    )

    perfil = np.zeros(
        altura,
        dtype=np.float32
    )

    perfil[1:-1] = np.median(
        diferenca,
        axis=1
    )

    candidatos = np.arange(
        minimo,
        maximo + 1
    )

    linhas = (
        candidatos[:, None]
        + np.arange(1, 8)[None, :] * casa
    )

    pontuacoes = np.median(
        perfil[linhas],
        axis=1
    )

    melhores = np.argsort(
        pontuacoes
    )[-40:]

    melhor_y = None
    melhor_pontuacao = -float("inf")

    for indice in melhores:

        y = int(candidatos[indice])

        claras = []
        escuras = []

        for linha in range(8):

            for coluna in range(8):

                inicio_x = x + coluna * casa
                inicio_y = y + linha * casa

                amostras = [
                    imagem[inicio_y + 10, inicio_x + 10],
                    imagem[inicio_y + 10, inicio_x + casa - 11],
                    imagem[inicio_y + casa - 11, inicio_x + 10],
                    imagem[inicio_y + casa - 11, inicio_x + casa - 11]
                ]

                cor = np.median(
                    amostras,
                    axis=0
                )

                if (linha + coluna) % 2 == 0:
                    claras.append(cor)
                else:
                    escuras.append(cor)

        claras = np.array(claras)
        escuras = np.array(escuras)

        media_claras = np.median(
            claras,
            axis=0
        )

        media_escuras = np.median(
            escuras,
            axis=0
        )

        contraste = np.linalg.norm(
            media_claras - media_escuras
        )

        dispersao = (
            np.median(
                np.linalg.norm(
                    claras - media_claras,
                    axis=1
                )
            )
            +
            np.median(
                np.linalg.norm(
                    escuras - media_escuras,
                    axis=1
                )
            )
        )

        if contraste < 10:
            continue

        pontuacao = (
            pontuacoes[indice]
            + contraste
            - dispersao * 1.5
        )

        if pontuacao > melhor_pontuacao:

            melhor_pontuacao = pontuacao
            melhor_y = y

    if melhor_y is None:

        raise TabuleiroNaoEncontrado(
            "Tabuleiro nao localizado."
        )

    return x, melhor_y, tamanho


def extrair_tabuleiro(imagem):

    global GEOMETRIA_ATUAL

    geometria = localizar_tabuleiro(imagem)

    if geometria != GEOMETRIA_ATUAL:

        print(
            "Tabuleiro localizado:",
            geometria
        )

    GEOMETRIA_ATUAL = geometria

    x, y, tamanho = geometria

    return imagem[
        y:y + tamanho,
        x:x + tamanho
    ].copy()


def obter_geometria():

    if GEOMETRIA_ATUAL is None:

        extrair_tabuleiro(
            capturar_tela()
        )

    return GEOMETRIA_ATUAL


def desenhar_grade(tabuleiro):

    imagem = tabuleiro.copy()

    for i in range(8):

        for j in range(8):

            x = j * SQUARE_SIZE
            y = i * SQUARE_SIZE

            cv2.rectangle(
                imagem,
                (x, y),
                (
                    x + SQUARE_SIZE - 1,
                    y + SQUARE_SIZE - 1
                ),
                (0, 255, 0),
                2
            )

            casa = f"{chr(97 + j)}{8 - i}"

            cv2.putText(
                imagem,
                casa,
                (x + 5, y + 25),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

    return imagem


if __name__ == "__main__":

    imagem = capturar_tela()

    tabuleiro = extrair_tabuleiro(imagem)

    grade = desenhar_grade(tabuleiro)

    caminho = SCREENSHOTS_DIR / "tabuleiro.png"

    cv2.imwrite(
        str(caminho),
        grade
    )

    print("Tabuleiro extraido com sucesso!")
    print("Geometria:", obter_geometria())
    print("Imagem salva em:", caminho)

    cv2.imshow(
        "Reconhecimento do tabuleiro",
        cv2.resize(grade, (720, 720))
    )

    cv2.waitKey(0)
    cv2.destroyAllWindows()