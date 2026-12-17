import subprocess
import time

from config import ADB_PATH


def verificar_conexao():

    resultado = subprocess.run(
        [str(ADB_PATH), "get-state"],
        capture_output=True,
        text=True
    )

    return resultado.stdout.strip() == "device"


def tocar(x, y):

    if not verificar_conexao():
        raise RuntimeError("Celular desconectado.")

    subprocess.run(
        [
            str(ADB_PATH),
            "shell",
            "input",
            "tap",
            str(x),
            str(y)
        ],
        check=True
    )

    print(f"Toque realizado: ({x}, {y})")


def main():

    print("=" * 50)
    print("CONTROLE ANDROID VIA ADB")
    print("=" * 50)

    if not verificar_conexao():

        print("Nenhum dispositivo conectado.")
        return

    print("Dispositivo conectado!")

    try:

        while True:

            print("\nInforme as coordenadas do toque.")

            x = int(input("Coordenada X: "))
            y = int(input("Coordenada Y: "))

            if not (0 <= x < 1080 and 0 <= y < 2340):

                print("Coordenadas fora da tela.")
                continue

            confirmar = input(
                "Confirmar toque? (s/n): "
            ).lower()

            if confirmar == "s":

                tocar(x, y)
                time.sleep(0.3)

            else:

                print("Toque cancelado.")

    except KeyboardInterrupt:

        print("\nControle encerrado.")


if __name__ == "__main__":
    main()