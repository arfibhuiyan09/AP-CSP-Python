# 11/27/26 v.1.0.0

from functools import cache
from sys import exit

from ansi import (
    BLUE,
    BOLD,
    DARK_GREY,
    GREEN,
    ITALIC,
    ORANGE,
    RED,
    RESET,
    UNDERLINE,
    WHITE,
    YELLOW,
)
from typewriter import type_effect

"""
Digit Guessing Game v1.1.0 // 11/27/26

Changelog:
    v1.0.0 - 10/04/26 - Initial release

    v1.1.0 - 12/26/26 - Added a Changelog to match typewriter.py for consistancy across the Repo
"""


def digit_game(constant_name, constant_value):

    #initialises counter at 0
    counter = 0 
    lives = 3
    user_history = []

    # @cache prevents the code to rerun
    @cache
    def print_once(text):
        print(text)

    #run if counter is less than the length of 100 digits of e or pi
    while counter < len(constant_value) and lives > 0:

        # used to index
        n = counter + 1

        # teen exclusion
        if 11 <= n % 100 <= 13:
            suffix = "th"
        # 1 = 1st, 2 = 2nd, etc
        else:
            suffix = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")

        # digit milestones
        if counter == 25:
            print_once(f"you have reached {ORANGE}{BOLD}25 digits! 🔥{RESET}\n")
        elif counter == 50:
            print_once(f"you have reached {ORANGE}{BOLD}50 digits! 🔥🔥{RESET} halfway there!\n")
        elif counter == 75:
            print_once(f"you have reached {ORANGE}{BOLD}75 digits! 🔥🔥🔥{RESET} almost there!\n")

        # make sure the user is only entering integers and not strings
        try:

            text = f"enter the {WHITE}{BOLD}{n}{suffix}{RESET} digit of {WHITE}{BOLD}{constant_name}{RESET}: "

            user_guess = input(text)

            user_guess = int(user_guess)

            # validates whether the user's guess is correct or not

            # if correct, print correct, add 1 to counter, and append user_guess in the user_history list
            if user_guess == int(constant_value[counter]):
                prompt = f"{GREEN}correct!\n{RESET}"
                type_effect(prompt,250)

                counter += 1
                user_history.append(user_guess)

            # if wrong, print wrong, calculate percentage, and exit the while loop
            else:
                lives -= 1
                print(f"{RED}{UNDERLINE}{BOLD}WRONG.{RESET} You have {lives} lives now.\n")

            if lives == 0:
                prompt = f"{RED}{UNDERLINE}{BOLD}WRONG; GAME OVER...{RESET} \nit was {GREEN}{BOLD}{constant_value[counter]}{RESET}... \nYou have answered {BOLD}{counter}{RESET} out of {BOLD}{len(constant_value)}{RESET} digits... {BOLD}({round((counter/len(constant_value))*100, 2)}%){RESET}"
                type_effect(prompt,250)
                prompt = f"these are the correct digits you entered: {WHITE}{BOLD}{user_history}{RESET}\n"
                type_effect(prompt,250)
        except ValueError:
            print(f"ERROR: {ITALIC}{RED}'{user_guess}'{RESET} was an invalid query. {RED}Try again!{RESET}")

    #print congratulatory message if the user somehow enters all of the digits
    if counter == len(constant_value):
        prompt = f"Wow, {ORANGE}{BOLD}you did it somehow{RESET}——{GREEN}{BOLD}good job! 🔥🔥🔥🔥{RESET}"
        type_effect(prompt,250)
        

while True:
    print("v.1.2.0 11/27/26 10:47PM EST\n\n")

    choice = input(f"do you want to practice the digits of {GREEN}{BOLD}e{RESET}, {BLUE}{BOLD}pi{RESET}, {YELLOW}{BOLD}phi{RESET}, or {DARK_GREY}{BOLD}sqrt(2){RESET}? ('{GREEN}{BOLD}e{RESET}' OR '{BLUE}{BOLD}pi{RESET}' OR '{YELLOW}{BOLD}phi{RESET}' OR '{DARK_GREY}{BOLD}sqrt(2){RESET}' OR 'q') ").lower().strip().replace("’", "'")

    match choice:
        case "e" | "euler" | "eulers" | "euler's number" | "eulers number":
            digit_game("e", "2718281828459045235360287471352662497757247093699959574966967627724076630353547594571382178525166427")
        case "pi" | "π" | "3.14" | "archimedes" | "archimedes constant":
            digit_game("pi", "3141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117067")
        case "phi" | "φ" | "golden ratio" | "the golden ratio" | "1.618":
            digit_game("phi", "1618033988749894848204586834365638117720309179805762862135448622705260462818902449707207204189391137")
        case "root 2" | "sqrt(2)" | "sqrt 2" | "square root of 2" | "√2":
            digit_game("sqrt(2)", "1414213562373095048801688724209698078569671875376948073176679737990732478462107038850387534327641572")
        case "q":
            print("oka byebye")
            exit()
        case _:
            print(f"ERROR: '{choice}' was an invalid response. Try again!")