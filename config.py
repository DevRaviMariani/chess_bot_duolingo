from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

ADB_PATH = Path(
    r"C:\adb\platform-tools\adb.exe"
)

STOCKFISH_PATH = (
    BASE_DIR
    / "stockfish"
    / "stockfish"
    / "stockfish-windows-x86-64-universal.exe"
)

SCREENSHOTS_DIR = BASE_DIR / "screenshots"
TEMPLATES_DIR = BASE_DIR / "templates"

SCREENSHOTS_DIR.mkdir(exist_ok=True)
TEMPLATES_DIR.mkdir(exist_ok=True)

# Coordenadas estimadas do tabuleiro
BOARD_X = 0
BOARD_Y = 809
BOARD_SIZE = 1080

# Dimensão de cada casa
SQUARE_SIZE = BOARD_SIZE // 8