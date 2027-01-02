import colorsys
import sys
import time

# --- Formatting & Reset ---
RESET = '\033[0m'
BOLD = '\033[1m'
DIM = '\033[2m'
ITALIC = '\033[3m'
UNDERLINE = '\033[4m'
BLINK_SLOW = '\033[5m'
BLINK_FAST = '\033[6m'
REVERSE = '\033[7m'
HIDDEN = '\033[8m'
STRIKETHROUGH = '\033[9m'

RESET_BOLD_DIM = '\033[22m'
RESET_ITALIC = '\033[23m'
RESET_UNDERLINE = '\033[24m'
RESET_BLINK = '\033[25m'
RESET_REVERSE = '\033[27m'
RESET_HIDDEN = '\033[28m'
RESET_STRIKETHROUGH = '\033[29m'

# --- Standard & Bright Colors ---
BLACK = '\033[30m'
DARK_GREY = '\033[90m'
RED = '\033[31m'
ORANGE = '\033[38;2;255;165;0m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
MAGENTA = '\033[35m'
CYAN = '\033[36m'
WHITE = '\033[37m'

BRIGHT_BLACK = '\033[90m'
BRIGHT_RED = '\033[91m'
BRIGHT_GREEN = '\033[92m'
BRIGHT_YELLOW = '\033[93m'
BRIGHT_BLUE = '\033[94m'
BRIGHT_MAGENTA = '\033[95m'
BRIGHT_CYAN = '\033[96m'
BRIGHT_WHITE = '\033[97m'

# --- Backgrounds & Cursor ---
BG_BLACK = '\033[40m'
BG_RED = '\033[41m'
BG_GREEN = '\033[42m'
BG_YELLOW = '\033[43m'
BG_BLUE = '\033[44m'
BG_MAGENTA = '\033[45m'
BG_CYAN = '\033[46m'
BG_WHITE = '\033[47m'
DEFAULT_BG = '\033[49m'

BG_BRIGHT_BLACK = '\033[100m'
BG_BRIGHT_RED = '\033[101m'
BG_BRIGHT_GREEN = '\033[102m'
BG_BRIGHT_YELLOW = '\033[103m'
BG_BRIGHT_BLUE = '\033[104m'
BG_BRIGHT_MAGENTA = '\033[105m'
BG_BRIGHT_CYAN = '\033[106m'
BG_BRIGHT_WHITE = '\033[107m'

CLEAR_SCREEN = '\033[2J'
CLEAR_LINE = '\033[K'
CURSOR_HOME = '\033[H'
FOREGROUND_RGB = '\033[38;2;{red};{green};{blue}m'

def rainbow_wave(text: str, duration: float = 4.0, delay: float = 0.04, speed: float = 1.0) -> None:
    if not text:
        return

    start_time = time.monotonic()

    while (elapsed := time.monotonic() - start_time) < duration:
        parts = []
        for i, char in enumerate(text):
            hue = (i / len(text) + elapsed * speed) % 1
            red, green, blue = (
                round(channel * 255)
                for channel in colorsys.hsv_to_rgb(hue, 1, 1)
            )
            color = FOREGROUND_RGB.format(red=red, green=green, blue=blue)
            parts.append(f"{color}{char}")

        sys.stdout.write("\r" + "".join(parts) + RESET)
        sys.stdout.flush()
        time.sleep(delay)

    print()


if __name__ == "__main__":
    rainbow_wave("Happy New Year!", duration=5, speed=0.5)   # Half speed (1 full cycle every 2 seconds)
    rainbow_wave("Happy New Year!", duration=5, speed=0.25)  # Quarter speed (1 full cycle every 4 seconds)
    rainbow_wave("Happy New Year!", duration=5, speed=0.1)   # Very slow, gentle shift

