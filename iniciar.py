import reconhecimento


MODALIDADES = {
    "1": ("Tradicional - Oscar", 809),
    "2": ("Temporizado - Treinamento", 759)
}


def iniciar():

    print("=" * 50)
    print("CHESS BOT - SELECIONE A MODALIDADE")
    print("=" * 50)

    print("\n1 - Tradicional (Oscar)")
    print("2 - Temporizado (Treinamento)")
    print("0 - Sair")

    while True:

        opcao = input(
            "\nEscolha a modalidade: "
        ).strip()

        if opcao == "0":
            return

        if opcao in MODALIDADES:
            break

        print("Opcao invalida.")

    nome, coordenada_y = MODALIDADES[opcao]

    reconhecimento.localizar_tabuleiro = (
        lambda imagem: (0, coordenada_y, 1080)
    )

    import main

    main.TEMPO_INICIO = 120
    main.TEMPO_RESPOSTA = 180
    main.TEMPO_CONFIRMACAO = 20

    main.INTERVALO = 0.5

    main.INTERVALO_TOQUE = 0.4

    confirmar_original = main.confirmar_jogada

    def confirmar_com_diagnostico(
        tabuleiro,
        jogada,
        templates,
        cor
    ):

        resultado = confirmar_original(
            tabuleiro,
            jogada,
            templates,
            cor
        )

        if resultado is None:

            esperado = tabuleiro.copy()
            esperado.push(jogada)

            print("\n" + "=" * 50)
            print("DIAGNOSTICO DE SINCRONIZACAO")
            print("=" * 50)

            print("\nTabuleiro esperado:")
            print(esperado)

            print(
                "\nFEN esperado:",
                esperado.board_fen()
            )

            try:

                fen_atual = main.ler_fen(
                    templates,
                    cor
                )

                print(
                    "\nFEN reconhecido:",
                    fen_atual
                )

            except Exception as erro:

                print(
                    "Erro na leitura:",
                    erro
                )

        return resultado

    main.confirmar_jogada = (
        confirmar_com_diagnostico
    )

    print("\nModalidade:", nome)
    print("BOARD_Y:", coordenada_y)

    main.main()


if __name__ == "__main__":

    iniciar()