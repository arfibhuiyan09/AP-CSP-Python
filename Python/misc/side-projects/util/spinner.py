# shoutout to googleAI for writing this, sometimes its okay to vibe-code some stuff

import sys
import time

from util.ansi import CYAN, GREEN, RESET


def spinner(message: str = "Loading...", duration: float = 3.0, color: str = CYAN) -> None:
    frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    start_time = time.monotonic()
    idx = 0

    while (time.monotonic() - start_time) < duration:
        frame = frames[idx % len(frames)]
        sys.stdout.write(f"\r{color}{frame}{RESET} {message}")
        sys.stdout.flush()
        time.sleep(0.08)
        idx += 1

    sys.stdout.write(f"\r{GREEN}✔{RESET} {message}\n")
    sys.stdout.flush()

def progress_bar(label: str = "Progress", duration: float = 3.0, width: int = 25, color: str = GREEN) -> None:
    steps = 50
    delay = duration / steps

    for step in range(steps + 1):
        filled = int((step / steps) * width)
        bar = "█" * filled + "░" * (width - filled)
        percent = int((step / steps) * 100)
        sys.stdout.write(f"\r{label}: {color}[{bar}]{RESET} {percent}%")
        sys.stdout.flush()
        time.sleep(delay)

    print()

if __name__ == "__main__":
    spinner("Connecting to server...", duration=2.5)
    progress_bar("Downloading assets", duration=2.5)


"""
HOW TO USE:

from util.spinner import spinner, progress_bar

spinner("Applying selection...", duration=2.0)


"""