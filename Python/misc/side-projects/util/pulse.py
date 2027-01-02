# shoutout to googleAI for writing this, sometimes its okay to vibe-code some stuff

import math
import sys
import time

from util.ansi import FOREGROUND_RGB, RESET


def pulse_text(text: str, rgb: tuple[int, int, int] = (0, 200, 255), duration: float = 4.0, speed: float = 1.0) -> None:
    text = str(text).strip()
    if not text:
        return

    start_time = time.monotonic()
    while (elapsed := time.monotonic() - start_time) < duration:
        # Oscillates smoothly between 0.25 (dim) and 1.0 (full brightness)
        brightness = 0.25 + 0.75 * (0.5 * (1 + math.sin(elapsed * speed * 2 * math.pi)))
        r, g, b = (round(c * brightness) for c in rgb)
        color = FOREGROUND_RGB.format(red=r, green=g, blue=b)
        sys.stdout.write(f"\r{color}{text}{RESET}")
        sys.stdout.flush()
        time.sleep(0.04)

    print()


if __name__ == "__main__":
    pulse_text("Pulsing text")
