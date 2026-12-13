# === Stage 38: Цветной вывод ===
# Project: RadioLogbook
import os


def _force_ansi() -> None:
    if os.environ.get("FORCE_COLOR"):
        os.environ["NO_COLOR"] = ""


def _should_use_color() -> bool:
    _force_ansi()
    if "NO_COLOR" in os.environ and os.environ["NO_COLOR"] != "":
        return False
    return os.environ.get("TERM") not in (None, "dumb")


class AnsiColor:
    CODES = {
        "reset": 0,
        "bold": 1,
        "dim": 2,
        "underline": 4,
        "black": 30,
        "red": 31,
        "green": 32,
        "yellow": 33,
        "blue": 34,
        "magenta": 35,
        "cyan": 36,
        "white": 37,
        "bright_black": 90,
        "bright_red": 91,
        "bright_green": 92,
        "bright_yellow": 93,
        "bright_blue": 94,
        "bright_magenta": 95,
        "bright_cyan": 96,
        "bright_white": 97,
        "bg_black": 40,
        "bg_red": 41,
        "bg_green": 42,
        "bg_yellow": 43,
        "bg_blue": 44,
        "bg_magenta": 45,
        "bg_cyan": 46,
        "bg_white": 47,
    }

    def __init__(self, color: str, *args: int) -> None:
        code = self.CODES[color]
        if args:
            code = 30 if code < 38 else 40
            code = str(code) + ";" + ";".join(str(a) for a in args)
        self._prefix = f"\033[{code}m"
        self._suffix = "\033[0m"

    def apply(self, text: str) -> str:
        if not _should_use_color():
            return text
        return f"{self._prefix}{text}{self._suffix}"

    def __call__(self, text: str) -> str:
        return self.apply(text)


class ColorPalette:
    def __init__(self) -> None:
        self.reset = AnsiColor("reset")
        self.bold = AnsiColor("bold")
        self.dim = AnsiColor("dim")
        self.red = AnsiColor("red")
        self.green = AnsiColor("green")
        self.yellow = AnsiColor("yellow")
        self.blue = AnsiColor("blue")
        self.cyan = AnsiColor("cyan")
        self.magenta = AnsiColor("magenta")
        self.bright_red = AnsiColor("bright_red")
        self.bright_green = AnsiColor("bright_green")
        self.bright_cyan = AnsiColor("bright_cyan")
        self.bright_white = AnsiColor("bright_white")
        self.bands = AnsiColor("bright_green")
        self.mode_ssb = AnsiColor("bright_blue")
        self.mode_cw = AnsiColor("bright_yellow")
        self.mode_ft8 = AnsiColor("bright_magenta")
        self.confirmations = AnsiColor("bright_cyan")
        self.operators = AnsiColor("bright_white")
        self.header = AnsiColor("bright_black")

    def title(self, text: str) -> str:
        return f"{self.header}{self.bold}{text}{self.reset}"
