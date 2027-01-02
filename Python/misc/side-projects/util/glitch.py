# shoutout to googleAI for writing this, sometimes its okay to vibe-code some stuff

import random
import string
import sys
import time

from util.ansi import BRIGHT_GREEN, CYAN, RED, RESET


def scramble_reveal(text: str, duration: float = 1.5, color: str = BRIGHT_GREEN) -> None:
    text = str(text).strip()
    if not text:
        return

    pool = string.ascii_letters + string.digits + "!@#$%^&*"
    steps = max(1, int(duration / 0.03))

    for step in range(steps + 1):
        locked = int((step / steps) * len(text))
        output = [
            char if (char == " " or i < locked) else random.choice(pool)
            for i, char in enumerate(text)
        ]
        sys.stdout.write(f"\r{color}{''.join(output)}{RESET}")
        sys.stdout.flush()
        time.sleep(0.03)

    print()

def glitch_flash(text: str, flashes: int = 6, delay: float = 0.07) -> None:
    text = str(text).strip()
    symbols = "#@$%&*!?/"

    for _ in range(flashes):
        corrupted = "".join(
            random.choice(symbols) if (c != " " and random.random() < 0.35) else c
            for c in text
        )
        color = random.choice([RED, CYAN, BRIGHT_GREEN])
        sys.stdout.write(f"\r{color}{corrupted}{RESET}")
        sys.stdout.flush()
        time.sleep(delay)

    sys.stdout.write(f"\r{text}\n")
    sys.stdout.flush()

if __name__ == "__main__":
    scramble_reveal("SYSTEM UNLOCKED", duration=1.2)
    glitch_flash("WARNING: OVERRIDE DETECTED")

"""
HOW TO USE:

from util.glitch import scramble_reveal, glitch_flash

scramble_reveal(selection)


"""