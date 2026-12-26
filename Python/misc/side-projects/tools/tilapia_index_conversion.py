"""

Digit Guessing Game v1.1.0 // 12/20/26

Changelog:

    v1.0.0 - 12/20/26 - Initial release

    v1.1.0 - 12/26/26 - Added a Changelog to match typewriter.py for consistancy across the Repo

-------------

CONVERSION LOG:

THIS IS BASED IN FAHRENHEIT

min = the lowest avg temperature before the nervous system collapses/falls unconscious/dies
max = the highest avg temperature before the nervous system collapses/falls unconscious/dies

Tilapia Range: 45-100 (A)
Human Range: 25-100 (B)

min_A = 45
max_A = 100

min_B = 25
max_B = 100

A' = dA/dB = (maxA - minA) / (maxB - minB) = 0.733 = 55/75
B' = dB/dA = (maxB - minB) / (maxA - minA) = 1.364 = 75/55


CONVERSION:

n = temperature of user input

tilapia to human:
   B = min_B + B'(n-min_A)
   B = 25 + (75/55)(n-45)

human to tilapia:
   A = min_A + A'(n-min_B)
   A = 45 + (55/75)(n-25)

-------------
"""

import math

from ansi import BLUE, BOLD, CYAN, GREEN, ITALIC, ORANGE, RED, RESET, UNDERLINE, WHITE


def converter(temperature, choice):
    if choice == "t-h":
        human_temp = 25 + (75/55) * (temperature-45)

        return human_temp, f"{BOLD}{RED}human heat_index (Hhi){RESET}"
    else:
        tilapia_temp = 45 + (55/75) * (temperature-25)

        return tilapia_temp, f"{BOLD}{GREEN}tilapia-index (ti){RESET}"

def format_message(message):
    default_style = f"{BOLD}{WHITE}"
    message = message.replace(RESET, f"{RESET}{default_style}")
    return f"{default_style}{message}{RESET}"

def main():
    while True:
        choice = input(f"Hello! Welcome to the {BOLD}{WHITE}tilapia-index converter!{RESET} would you like to convert from {BOLD}{RED}tilapia-index to human heat-index{RESET} or {BOLD}{GREEN}human heat-index to tilapia-index?{RESET} ('{BOLD}{RED}t-h{RESET}' OR '{BOLD}{GREEN}h-t{RESET}') \n{BOLD}{WHITE}").strip().lower()
        print(RESET, end="")

        if choice == "t-h":
            temperature_tag = f"{BOLD}{RED}tilapia-index to human heat-index{RESET}: "
            break
        elif choice == "h-t":
            temperature_tag = f"{BOLD}{GREEN}human heat-index to tilapia-index{RESET}: "
            break
        else:
            print(f"{BOLD}{ITALIC}{UNDERLINE}{RED}Invalid response{RESET}, try again!\n")

    while True:
        try:
            raw_input = input(f"{RESET}okay, enter the {BOLD}{WHITE}temperature (in fahrenheit){RESET} you want to convert from {temperature_tag}{BOLD}{WHITE}")
            print(RESET, end="")
            temperature = float(raw_input)
        except ValueError:
            print(f"{BOLD}{ITALIC}{UNDERLINE}{RED}Invalid response, '{raw_input}' is not a valid finite number.{RESET} Try again!\n")
            continue

        if not math.isfinite(temperature):
            print(f"{BOLD}{ITALIC}{UNDERLINE}{RED}Invalid response, '{raw_input}' is not a valid finite number.{RESET} Try again!\n")
            continue
        break

    converted_temp, converted_temperature_tag = converter(temperature, choice)

    print(f"{BOLD}{WHITE}CONVERSION: {temperature}{RESET} {temperature_tag}is {BOLD}{WHITE}{round(converted_temp,2)} {converted_temperature_tag}!\n")

    if choice == "t-h":
        messages = {
            110: f"At 110°F or higher, a person could face {BOLD}{UNDERLINE}{RED}lethal heat...{RESET}",
            105: f"At this dangerously high temperature, a person would be in {BOLD}{RED}serious danger{RESET} and need to cool down immediately.",
            100: f"In this {BOLD}{RED}extreme heat{RESET}, a person would feel dangerously hot.",
            95: f"In this {BOLD}{ORANGE}sweltering weather{RESET}, most people would seek air conditioning.",
            90: f"In this {ORANGE}intense heat{RESET}, a person would feel seriously hot and need to take it easy.",
            85: f"On a {ORANGE}very hot day{RESET} like this, a person would likely seek shade.",
            80: f"In {ITALIC}warm weather{RESET} like this, a person might feel {ORANGE}hot and uncomfortable{RESET}, especially in the sun.",
            75: f"At this {BOLD}{GREEN}pleasantly warm{RESET} temperature, a person would likely feel comfortable.",
            70: f"In {BOLD}{GREEN}comfortable weather{RESET} like this, many people would feel at ease.",
            65: f"In {ITALIC}mild, slightly cool weather{RESET}, a person might prefer a {GREEN}light layer{RESET}.",
            60: f"As the weather turns {CYAN}chilly{RESET}, a person might reach for a sweater.",
            55: f"In {CYAN}cool weather{RESET} like this, most people would wear a jacket.",
            50: f"On a {CYAN}cold, brisk day{RESET}, a person would likely bundle up.",
            45: f"In {BOLD}{CYAN}quite cold weather{RESET}, a person would welcome a warm coat.",
            40: f"In {BOLD}{CYAN}very cold weather{RESET}, a person would need a proper winter coat.",
            32: f"Near {BOLD}{BLUE}freezing{RESET}, a person would need to keep warm and watch for {CYAN}icy spots{RESET}.",
            20: f"In {BOLD}{BLUE}bitterly cold weather{RESET}, a person would need to bundle up.",
            10: f"At this {BOLD}{BLUE}dangerously low temperature{RESET}, a person could {BOLD}{WHITE}harm exposed skin{RESET} and would need to get somewhere warm.",
            0: f"At or just above 0°, a person would face {BOLD}{UNDERLINE}{BLUE}extreme cold{RESET} and need to limit time outside.",
        }


        # sorted() sorts the dict, (reverse=True) orders the temperature keys from high to low.
        # when a specific threshold is met (like temp = 64), next() will grab the message for that range that fits temp
        # falling back to the default message if temp is below all thresholds.

        message = next(
            (
                messages[threshold]
                for threshold in sorted(messages, reverse=True)
                if converted_temp >= threshold
            ),
            f"Below 0°, a person would face {BOLD}{UNDERLINE}{BLUE}extreme cold{RESET} and need to get somewhere {BOLD}{WHITE}warm.{RESET}",
        )

        print(f"{BOLD}{WHITE}What does this mean?{RESET} This means that if a tilapia feels like its {BOLD}{WHITE}{temperature}{GREEN} ti{RESET}, a human would feel like its {BOLD}{WHITE}{round(converted_temp,2)} {RED}Hhi!\n")
        print(format_message(message))
    else:
        messages = {
            100: f"Meanwhile, the tilapia is probably on its side, {BOLD}{UNDERLINE}{RED}dead...{RESET}",
            93: f"At this high temperature, the tilapia is probably in {BOLD}{RED}agony{RESET} as heat receptors (like TRPV1) fire rapid distress bursts into the hypothalamus...",
            87: f"At this temperature, the tilapia is probably {BOLD}{ORANGE}overstimulated{RESET} as heat-activated channels begin firing faster, nudging the brain to seek deeper, shaded water...",
            79: f"{BOLD}{GREEN}This temperature is just {UNDERLINE}right{RESET}, the tilapia is probably happily swimming in the river or lake!",
            71: f"{ITALIC}It's a little bit colder than ideal{RESET}, nevertheless, the tilapia is still {BOLD}{GREEN}comfortable enough to swim.{RESET}",
            61: f"OK, it's {CYAN}cold{RESET}, the tilapia is likely {BOLD}{WHITE}awake and alert enough to swim away from danger, but feels {CYAN}sluggish...{RESET}",
            51: f"At this coldness, the tilapia goes in {BOLD}{WHITE}deep lethargy{RESET}: Digestion {BOLD}{WHITE}shuts off completely{RESET}, muscles feel {BOLD}{WHITE}stiff and unresponsive{RESET}, and it hovers {CYAN}motionless{RESET} near the bottom to save energy...",
            45: f"At this intense temperature, the tilapia likely {BOLD}{WHITE}lost all motor-function{RESET} and falls under a {BOLD}{BLUE}numb, unconscious coma...{RESET}",
        }


        # same thing here
        message = next(
            (
                messages[threshold]
                for threshold in sorted(messages, reverse=True)
                if converted_temp >= threshold
            ),
            f"Meanwhile, the tilapia is probably on it's side, {BOLD}{UNDERLINE}{BLUE}dead...{RESET}",
        )

        print(f"{BOLD}{WHITE}What does this mean?{RESET} This means that if a human feels like its {BOLD}{WHITE}{temperature} {RED}Hhi{RESET}, a tilapia would feel like its {BOLD}{WHITE}{round(converted_temp,2)} {GREEN}ti!\n")
        print(format_message(message))

    while True:
        read_documentation = input(f"{RESET}\nWould you like to read the documentation log / the math behind the conversion? (y/n)\n{BOLD}{WHITE}").strip().lower()
        print(RESET, end="")

        if read_documentation in ("y", "yes"):
            print(__doc__)
            break
        elif read_documentation in ("n", "no"):
            break
        else:
            print(f"{BOLD}{ITALIC}{UNDERLINE}{RED}Invalid response{RESET}, enter y or n.\n")


main()