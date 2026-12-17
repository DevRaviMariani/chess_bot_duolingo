import subprocess
import cv2
import numpy as np

from config import ADB_PATH, SCREENSHOTS_DIR


def capturar_tela():

    resultado = subprocess.check_output([
        str(ADB_PATH),
        "exec-out",
        "screencap",
        "-p"
    ])

    imagem = cv2.imdecode(
        np.frombuffer(resultado, np.uint8),
        cv2.IMREAD_COLOR
    )

    if imagem is None:
        raise RuntimeError("Erro ao capturar a tela.")

    return imagem


if __name__ == "__main__":

    imagem = capturar_tela()

    caminho = SCREENSHOTS_DIR / "captura.png"

    cv2.imwrite(str(caminho), imagem)

    altura, largura = imagem.shape[:2]

    print("Captura realizada com sucesso!")
    print(f"Resolução: {largura} x {altura}")
    print(f"Imagem salva em: {caminho}")