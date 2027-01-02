import re
import sys
import time

from ansi import BOLD, GREEN, RED, RESET, WHITE

_ANSI_TOKEN_RE = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]|.", re.DOTALL)


def my_program():

    """

    Typewriter Generator:

    This script essentially simulates a Typewriter effect by spacing each letter with a list() function, then using a for loop
    to iterate through each index with a end="", flush=True to suppress the new line, and force the output to display; allowing the user to see the live effect.

    How to Use:
        1. Documentation Prompt:
        - Enter 'y' or 'yes' to display these instructions.
        - Enter 'n' or 'no' (or press Enter) to skip directly to the program.

        2. Enter Text:
        - Type the word or phrase you want to animate and press Enter.

        3. Select Animation Speed (WPM):
        - Choose one of the five supported integer speeds:
            * 160 WPM (0.075s delay per character - Slower, deliberate pace)
            * 200 WPM (0.060s delay per character - Moderate pace)
            * 240 WPM (0.050s delay per character - Standard fast pace)
            * 280 WPM (0.0429s delay per character - Quick typing)
            * 320 WPM (0.0375s delay per character - Very fast typing)
        - Enter 'custom' to specify a different positive whole-number speed.

        4. Repeat or Exit:
        - After the animation finishes, enter 'y' or 'yes' to animate a new word, 
            or 'n' or 'no' to exit the script.

    Changelog:
    v1.0.0 - 12/01/26 - Initial release

    v1.1.0 - 12/01/26 - This script now allows users to change the speec of the typewriter from a pre-selected menu.
                      - This script also has robust input validations, ensuring the program does not easily crash.

    v1.2.0 - 12/24/26 - Added a "custom speed" functionality so it does not error anymore when a preset speed is not chosen anymore
                      - Added ANSI Text Formatting

    v1.3.0 - 12/26/26 - Renamed effect() to type_effect() to be more readable
                      - Established a loop to match each ANSI escape sequence as one token and other text one character at a time.
                        - Removed ANSI Text Formatting
    """

def type_effect(word, anim_speed):

    try:
        anim_speed_val = speed(anim_speed)
        delay = float(anim_speed_val)
        
        if delay < 0:
            raise ValueError(f"{BOLD}{RED}Delay cannot be negative{RESET}")

        print()

        # this matchs each ANSI escape sequence as one token and other text one character at a time.

        # i would like to thank Mr. GitHub Copilot for this work :heart:
            # dw the rest of this code is made by me

        for token in _ANSI_TOKEN_RE.findall(word):
            print(token, end="", flush=True)
            if not token.startswith("\x1b["):
                time.sleep(delay)
        return True

    except ValueError:
        print(f"{BOLD}{RED}ERROR 422: '{anim_speed}' is not a valid positive number. Please try again.{RESET}\n")
        return False
    except TypeError:
        print(f"{BOLD}{RED}ERROR 404: '{anim_speed}' was not a valid option. Please try again.{RESET}\n")
        return False

    return True

def speed(anim_speed):

    custom_anim_speed_WPM = anim_speed

    SPEED_DICT = {
        160: 0.075,
        200: 0.06,
        240: 0.05,
        280: 0.0429,
        320: 0.0375,
        custom_anim_speed_WPM: 60 / (custom_anim_speed_WPM * 5)
    }

    anim_speed_val = SPEED_DICT.get(anim_speed)

    return anim_speed_val

def main():

    while True:
        try:
            docstring = input("Do you want to see the documentation for this script? (y/n) ").lower().strip()

            if docstring in ["yes", "y"]:
                print(my_program.__doc__) 

            word = input("What word do you want to be animated in a typewriter style? ")

            while True:
                anim_speed = input(f"How fast do you want the animation to be in WPM? {BOLD}{WHITE}('160', '200', '240', '280', '320', 'custom'){RESET} ").strip().lower()

                if anim_speed == "custom":
                    while True:
                        try:
                            anim_speed = int(input("Define your desired animation speed (int only!): ").strip())
                            if anim_speed <= 0:
                                raise ValueError
                            break
                        except ValueError:
                            print(f"{BOLD}{RED}ERROR 401: enter a positive whole-number WPM. Try again.{RESET}\n")
                    break

                if anim_speed in ["160", "200", "240", "280", "320"]:
                    anim_speed = int(anim_speed)
                    break

                print(f"{BOLD}{RED}ERROR 404: Not a valid answer choice, Try again.{RESET}")
                

            completion_status = type_effect(word, anim_speed)

            if completion_status: 

                print(f"{BOLD}{GREEN}\nDone! ✔{RESET}")

                while True:
                    choice = input("\n\nDo you want to try again with a different word? (y/n) ").lower().strip()
        
                    if choice in ["y", "yes"]:
                        break
                    elif choice in ["n", "no"]:
                        print("oka")
                        sys.exit()
                    else:
                        print(f"{BOLD}{RED}ERROR 404: '{choice}' was an invalid choice! Try again.{RESET}\n")
        except ValueError:
                print(f"{BOLD}{RED}ERROR 400: you typed in a string when the program expected a integer. Try again.{RESET}\n")

if __name__ == "__main__":
    main()