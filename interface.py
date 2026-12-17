import tkinter as tk
from tkinter import ttk
import chess

from movimentos import casa_para_coordenadas


class InterfaceChess:

    def __init__(self, root):

        self.root = root
        self.root.title("Chess Bot - Painel de Controle")
        self.root.geometry("1080x800")
        self.root.minsize(1000, 750)
        self.root.configure(bg="#101820")

        self.tabuleiro = chess.Board()
        self.cor = chess.WHITE
        self.tamanho_casa = 75
        self.selecionada = None

        self.status = tk.StringVar(value="Aguardando")
        self.coordenadas = tk.StringVar(value="Selecione uma casa")
        self.orientacao = tk.StringVar(value="Brancas")

        self.pecas = {
            "K": "♔",
            "Q": "♕",
            "R": "♖",
            "B": "♗",
            "N": "♘",
            "P": "♙",
            "k": "♚",
            "q": "♛",
            "r": "♜",
            "b": "♝",
            "n": "♞",
            "p": "♟"
        }

        self.criar_interface()
        self.desenhar_tabuleiro()

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.encerrar
        )

    def criar_interface(self):

        tk.Label(
            self.root,
            text="CHESS BOT",
            font=("Segoe UI", 24, "bold"),
            bg="#101820",
            fg="#FFFFFF"
        ).pack(pady=(15, 5))

        tk.Label(
            self.root,
            text="Painel de monitoramento e visão computacional",
            font=("Segoe UI", 11),
            bg="#101820",
            fg="#91A4B0"
        ).pack(pady=(0, 15))

        principal = tk.Frame(
            self.root,
            bg="#101820"
        )

        principal.pack(
            fill="both",
            expand=True,
            padx=20
        )

        self.canvas = tk.Canvas(
            principal,
            width=640,
            height=640,
            bg="#101820",
            highlightthickness=0
        )

        self.canvas.pack(
            side="left",
            padx=10
        )

        self.canvas.bind(
            "<Button-1>",
            self.selecionar_casa
        )

        lateral = tk.Frame(
            principal,
            bg="#1C2933",
            padx=20,
            pady=20
        )

        lateral.pack(
            side="right",
            fill="both",
            expand=True,
            padx=10
        )

        self.criar_titulo(lateral, "STATUS DO SISTEMA")
        self.criar_valor(lateral, self.status)

        self.criar_titulo(lateral, "ORIENTAÇÃO")
        self.criar_valor(lateral, self.orientacao)

        self.criar_titulo(lateral, "COORDENADAS")
        self.criar_valor(lateral, self.coordenadas)

        self.criar_titulo(lateral, "REGISTRO DE EVENTOS")

        self.logs = tk.Text(
            lateral,
            height=10,
            width=25,
            bg="#101820",
            fg="#A8DADC",
            font=("Consolas", 10),
            relief="flat",
            wrap="word"
        )

        self.logs.pack(
            fill="both",
            expand=True,
            pady=10
        )

        ttk.Button(
            lateral,
            text="Iniciar",
            command=self.iniciar
        ).pack(fill="x", pady=4)

        ttk.Button(
            lateral,
            text="Pausar",
            command=self.pausar
        ).pack(fill="x", pady=4)

        ttk.Button(
            lateral,
            text="Inverter tabuleiro",
            command=self.inverter
        ).pack(fill="x", pady=4)

        ttk.Button(
            lateral,
            text="Encerrar",
            command=self.encerrar
        ).pack(fill="x", pady=4)

        self.registrar(
            "Interface inicializada."
        )

    def criar_titulo(self, frame, texto):

        tk.Label(
            frame,
            text=texto,
            font=("Segoe UI", 10, "bold"),
            bg="#1C2933",
            fg="#91A4B0"
        ).pack(
            anchor="w",
            pady=(12, 3)
        )

    def criar_valor(self, frame, variavel):

        tk.Label(
            frame,
            textvariable=variavel,
            font=("Segoe UI", 13),
            bg="#1C2933",
            fg="#FFFFFF",
            justify="left",
            wraplength=260
        ).pack(
            anchor="w",
            pady=5
        )

    def registrar(self, mensagem):

        self.logs.insert(
            "end",
            mensagem + "\n"
        )

        self.logs.see("end")

    def desenhar_tabuleiro(self):

        self.canvas.delete("all")

        tamanho = self.tamanho_casa
        margem = 20

        for linha in range(8):

            for coluna in range(8):

                if self.cor == chess.WHITE:

                    arquivo = coluna
                    rank = 7 - linha

                else:

                    arquivo = 7 - coluna
                    rank = linha

                casa = chess.square(
                    arquivo,
                    rank
                )

                nome = chess.square_name(casa)

                x1 = margem + coluna * tamanho
                y1 = margem + linha * tamanho

                x2 = x1 + tamanho
                y2 = y1 + tamanho

                cor_casa = (
                    "#D0D9DB"
                    if (linha + coluna) % 2 == 0
                    else "#526A78"
                )

                self.canvas.create_rectangle(
                    x1,
                    y1,
                    x2,
                    y2,
                    fill=cor_casa,
                    outline=""
                )

                if casa == self.selecionada:

                    self.canvas.create_rectangle(
                        x1,
                        y1,
                        x2,
                        y2,
                        outline="#FFD166",
                        width=5
                    )

                self.canvas.create_text(
                    x1 + 10,
                    y1 + 10,
                    text=nome,
                    font=("Consolas", 9),
                    fill="#18242C"
                    if (linha + coluna) % 2 == 0
                    else "#FFFFFF"
                )

                peca = self.tabuleiro.piece_at(casa)

                if peca:

                    simbolo = self.pecas[
                        peca.symbol()
                    ]

                    self.canvas.create_text(
                        x1 + tamanho / 2,
                        y1 + tamanho / 2,
                        text=simbolo,
                        font=("Segoe UI Symbol", 42),
                        fill="#FFFFFF"
                        if peca.color
                        else "#101820"
                    )

    def selecionar_casa(self, evento):

        coluna = (
            evento.x - 20
        ) // self.tamanho_casa

        linha = (
            evento.y - 20
        ) // self.tamanho_casa

        if not (
            0 <= coluna < 8
            and 0 <= linha < 8
        ):
            return

        if self.cor == chess.WHITE:

            casa = chess.square(
                coluna,
                7 - linha
            )

        else:

            casa = chess.square(
                7 - coluna,
                linha
            )

        self.selecionada = casa

        nome = chess.square_name(casa)

        x, y = casa_para_coordenadas(
            casa,
            self.cor
        )

        self.coordenadas.set(
            f"Casa: {nome}\n"
            f"X: {x}\n"
            f"Y: {y}"
        )

        self.registrar(
            f"Casa {nome}: ({x}, {y})"
        )

        self.desenhar_tabuleiro()

    def iniciar(self):

        self.status.set("Interface ativa")

        self.registrar(
            "Modo de visualização iniciado."
        )

    def pausar(self):

        self.status.set("Pausado")

        self.registrar(
            "Interface pausada."
        )

    def inverter(self):

        self.cor = not self.cor

        self.orientacao.set(
            "Brancas"
            if self.cor
            else "Pretas"
        )

        self.selecionada = None

        self.coordenadas.set(
            "Selecione uma casa"
        )

        self.desenhar_tabuleiro()

        self.registrar(
            "Orientação invertida."
        )

    def encerrar(self):

        self.root.destroy()


if __name__ == "__main__":

    root = tk.Tk()

    app = InterfaceChess(root)

    root.mainloop()