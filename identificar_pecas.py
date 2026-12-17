import cv2
import numpy as np

from config import TEMPLATES_DIR, SQUARE_SIZE
from reconhecimento import extrair_tabuleiro
from captura import capturar_tela


SIMBOLOS = {
    "torre_preta": "r",
    "cavalo_preto": "n",
    "bispo_preto": "b",
    "dama_preta": "q",
    "rei_preto": "k",
    "peao_preto": "p",
    "torre_branca": "R",
    "cavalo_branco": "N",
    "bispo_branco": "B",
    "dama_branca": "Q",
    "rei_branco": "K",
    "peao_branco": "P",
    "vazio": "."
}


TAMANHO = 64


def preparar_imagem(imagem):

    imagem = cv2.resize(
        imagem,
        (TAMANHO, TAMANHO),
        interpolation=cv2.INTER_AREA
    )

    imagem = imagem.astype(np.float32)

    cantos = np.concatenate([
        imagem[:5, :5].reshape(-1, 3),
        imagem[:5, -5:].reshape(-1, 3),
        imagem[-5:, :5].reshape(-1, 3),
        imagem[-5:, -5:].reshape(-1, 3)
    ])

    fundo = np.median(
        cantos,
        axis=0
    )

    diferenca = np.linalg.norm(
        imagem - fundo,
        axis=2
    )

    mascara = np.clip(
        (diferenca - 10) / 30,
        0,
        1
    )

    return imagem, mascara


def carregar_templates():

    templates = []

    for arquivo in TEMPLATES_DIR.glob("*.png"):

        nome = arquivo.stem.rsplit("_", 1)[0]

        imagem = cv2.imread(str(arquivo))

        if imagem is None:
            continue

        if nome not in SIMBOLOS:
            continue

        templates.append((
            SIMBOLOS[nome],
            preparar_imagem(imagem)
        ))

    if not templates:

        raise RuntimeError(
            "Nenhum template encontrado."
        )

    return templates


def identificar_casa(imagem, templates):

    imagem, mascara = preparar_imagem(imagem)

    if np.mean(mascara) < 0.025:
        return "."

    melhor_peca = "."
    menor_erro = float("inf")

    for simbolo, dados in templates:

        template, mascara_template = dados

        uniao = np.maximum(
            mascara,
            mascara_template
        )

        intersecao = np.minimum(
            mascara,
            mascara_template
        )

        erro_formato = (
            np.sum(
                np.abs(
                    mascara - mascara_template
                )
            )
            / max(np.sum(uniao), 1)
        )

        diferenca_cor = np.mean(
            np.abs(imagem - template),
            axis=2
        ) / 255

        erro_cor = (
            np.sum(
                diferenca_cor * intersecao
            )
            / max(np.sum(intersecao), 1)
        )

        erro = (
            erro_formato
            + erro_cor * 0.55
        )

        if erro < menor_erro:

            menor_erro = erro
            melhor_peca = simbolo

    return melhor_peca


def identificar_tabuleiro(imagem, templates):

    tabuleiro = extrair_tabuleiro(imagem)

    resultado = []

    for linha in range(8):

        pecas = []

        for coluna in range(8):

            x = coluna * SQUARE_SIZE
            y = linha * SQUARE_SIZE

            casa = tabuleiro[
                y:y + SQUARE_SIZE,
                x:x + SQUARE_SIZE
            ]

            peca = identificar_casa(
                casa,
                templates
            )

            pecas.append(peca)

        resultado.append(pecas)

    return resultado


if __name__ == "__main__":

    templates = carregar_templates()

    print(
        f"Templates carregados: {len(templates)}"
    )

    imagem = capturar_tela()

    tabuleiro = identificar_tabuleiro(
        imagem,
        templates
    )

    print("\nTabuleiro reconhecido:\n")

    for linha in tabuleiro:

        print(" ".join(linha))