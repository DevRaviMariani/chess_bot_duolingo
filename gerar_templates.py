import cv2

from captura import capturar_tela
from reconhecimento import extrair_tabuleiro
from config import SQUARE_SIZE, TEMPLATES_DIR

POSICAO_INICIAL = [
    "rnbqkbnr",
    "pppppppp",
    "........",
    "........",
    "........",
    "........",
    "PPPPPPPP",
    "RNBQKBNR"
]

NOMES = {
    "r": "torre_preta",
    "n": "cavalo_preto",
    "b": "bispo_preto",
    "q": "dama_preta",
    "k": "rei_preto",
    "p": "peao_preto",
    "R": "torre_branca",
    "N": "cavalo_branco",
    "B": "bispo_branco",
    "Q": "dama_branca",
    "K": "rei_branco",
    "P": "peao_branco",
    ".": "vazio"
}

imagem = capturar_tela()
tabuleiro = extrair_tabuleiro(imagem)

contador = 0

for linha in range(8):
    for coluna in range(8):

        x = coluna * SQUARE_SIZE
        y = linha * SQUARE_SIZE

        casa = tabuleiro[
            y:y + SQUARE_SIZE,
            x:x + SQUARE_SIZE
        ]

        peca = POSICAO_INICIAL[linha][coluna]

        coordenada = f"{chr(97 + coluna)}{8 - linha}"

        nome = NOMES[peca]

        caminho = TEMPLATES_DIR / f"{nome}_{coordenada}.png"

        cv2.imwrite(str(caminho), casa)

        contador += 1

        print(f"Salvo: {caminho.name}")

print(f"\nTotal de imagens geradas: {contador}")