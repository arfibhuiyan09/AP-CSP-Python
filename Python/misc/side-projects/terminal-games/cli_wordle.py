"""
CLI-Wordle v1.2.1 // 12/30/26

Changelog:
    v1.0.0 - 12/30/26 - Initial release

    v1.0.1 - 12/30/26 - Fixed bugs regarding crashing when offline
                            - Added flags (api_online, is_valid) to guide the code to specific sections
                            - Wrapped a try-except block around the API request to verify words incase connection ceases midway through
                      - Added comments around 'hard-to-understand' blocks of code
    
    v1.1.0 - 12/30/26 - Added a modular API hint system (imports.CLI_WORDLE.hints.py) using Datamuse definitions
                      - Filtered startup API words by frequency (md=f > 5.0) to remove obscure words
                      - Added 'create' mode to let players set a custom mystery word
                      - Refactored input checks into a reusable input_validation() function and consolidated exception handling

    v1.2.0 - 12/31/26 - Moved the MYSTERY_WORD_BANK list outside the program to modularlise the script (imports.CLI_WORDLE.offline_words) --> main feature
                            - Overhauled the word banks to have 2 seperate word banks
                                - SOLUTION_WORDS[] has 1362 words
                                - ALLOWED_GUESSES[] has 12,504 words
                      - Prevented script recursion after losing by removing the recalling of the main() function
                      - Added ANSI text formatting via ansi.py

    v1.2.1 - 12/31/26 - Removed all global variables and parameters in the main(), instead putting all the variables inside the main() function
                      - Readded the correct URL for the Datamuse API (that i forgot to fix while testing offline-features in v.1.2.0)


"""

import random
import sys

import requests
from ansi import BOLD, GREEN, RED, RESET, WHITE, YELLOW
from imports.CLI_WORDLE.hints import (
    APIOfflineError,
    InsufficientHintError,
    hint_algorithm,
)
from imports.CLI_WORDLE.offline_words import ALLOWED_GUESSES, SOLUTION_WORDS


class WordLengthError(Exception):
    pass

class CharTypeError(Exception):
    pass

class NotAWordError(Exception):
    pass

class CreateValidationError(Exception):
    pass

def input_validation(answer, create):

    error = False

    if len(answer) != 5:
    
        if len(answer) > 5:
            noun = "more than"
        else:
            noun = "less than"

        error = True
        if not create:
            raise WordLengthError(f"{BOLD}{RED}ERROR: You can not enter a word that has {noun} 5 letters.{RESET} Try again!\n")

    if not answer.isalpha():
        error = True
        if not create:
            raise CharTypeError(f"{BOLD}{RED}ERROR: You can not enter a word that has non-letter characters.{RESET} Try again!\n")

    # if the API is online (eg. can recieve and send data), use the API to verify words
    if api_online:
        # check for an API error, including network or HTTP failures.
        try:
            response = requests.get(
                "https://api.datamuse.com/words",
                params={"sp": answer, "max": 1},
                timeout=3,
            )
            response.raise_for_status()
            data = response.json()
            is_valid = bool(data and data[0]["word"] == answer)

        # if the API goes offline mid-code, activate this block
        except requests.exceptions.RequestException:
            is_valid = answer in ALLOWED_GUESSES
    else:
        is_valid = answer in ALLOWED_GUESSES

    # if the word isn't valid, it's not a real world.
    if not is_valid:
        error = True
        if not create:
            raise NotAWordError(f"{BOLD}{RED}ERROR: You must enter in a real english word, not '{answer}'.{RESET} Try again!\n")

    return error, answer


MYSTERY_WORD_BANK = SOLUTION_WORDS

try:
    # gets 1000 words from datamuse to put it in the MYSTERY_WORD_BANK list
    response = requests.get(
        "https://api.datamuse.com/words",
        params={"sp": "?????", "max": 1000, "md": "f"},
        timeout=3,
    )
    response.raise_for_status()
    data = response.json()

    # puts words from datamuse in MYSTERY_WORD_BANK[] lowercased, if the words are strictly letters, and if they are somewhat common
    MYSTERY_WORD_BANK = []
    for entry in data:
        if (entry["word"].isalpha() and "tags" in entry) and (float(entry["tags"][0].split(":")[1]) > 5.0):
            MYSTERY_WORD_BANK.append(entry["word"].lower())

    api_online = True
    print(f"{BOLD}{GREEN}Connected to the Datamuse Word API ✅{RESET}\n")
# if theres no internet, or the server is offline, use the preset MYSTERY_WORD_BANK list
except requests.exceptions.RequestException:
    print(f"{BOLD}{RED}Could not reach the Datamuse Word API ❌{RESET}; using the default word list.")
    api_online = False







def main():

    win = False
    lives = 5
    hints = 2
    iterations = 0

    mystery_word = random.choice(MYSTERY_WORD_BANK)
    # mystery_word = "would"

    while not win:
        feedback_list = ["⬛", "⬛", "⬛", "⬛", "⬛"]

        try:
            prompt = (
                f"Guess the {BOLD}{WHITE}5-letter word ({lives} lives left){RESET} | "
                f"type {YELLOW}'hint'{RESET} for a clue, remaining hints available: {BOLD}{WHITE}{hints}{RESET} | "
                f"or type {GREEN}'create'{RESET} if you want to create your own wordle): "
            )

            answer = input(prompt).lower().strip()

            # HINT

            if answer in ("h", "hint", "clue"):
                hints, iterations = hint_algorithm(mystery_word, hints, iterations)
                continue

            if answer in ("c", "create"):
                create = True
                # if the API is disconnected, pick a word
                if not api_online:
                    print("Offline mode: choose your custom word from this list:")
                    print(MYSTERY_WORD_BANK)

                checker = input(f"What do you want the word to be? {BOLD}{WHITE}").lower().strip()
                print(RESET, end="")

                error, answer = input_validation(checker, create)

                if error:
                    raise CreateValidationError(f"{BOLD}{RED}ERROR: This is not an acceptable word to use as the password.{RESET} The mystery word has {BOLD}{RED}NOT{RESET} Changed. Try Again.\n")
                else:
                    mystery_word = answer
                    continue

            create = False
            input_validation(answer, create)
            
            letter_counts = {}

            for letter in mystery_word:
                if letter in letter_counts:
                    letter_counts[letter] += 1
                else:
                    letter_counts[letter] = 1

            for char in range(5):
                if answer[char] == mystery_word[char]:
                    letter_counts[answer[char]] -= 1

                    feedback_list[char] = "🟩"

            for char in range(5):
                if feedback_list[char] == "🟩":
                    pass
                else:
                    if (answer[char] in letter_counts) and (letter_counts[answer[char]] > 0):
                        feedback_list[char] = "🟨"

                        letter_counts[answer[char]] -= 1

            print("".join(feedback_list))

            if feedback_list == ["🟩", "🟩", "🟩", "🟩", "🟩"]:
                tries = 6 - lives

                if tries == 1:
                    word = "attempt"
                else:
                    word = "attempts"

                print(f"{BOLD}{GREEN}You Won!{RESET} the answer was {BOLD}{WHITE}{mystery_word}!{RESET} You got it in {BOLD}{WHITE}{tries} {word}.{RESET}")
                win = True
            else:
                lives -= 1

            if lives == 0 and not win:

                while True:
                    play_again = input(f"{BOLD}{RED}You Lost...{RESET} the answer was {BOLD}{WHITE}{mystery_word}...{RESET} Would you like to try again? (y/n) ").lower().strip()
                    if play_again in ['y', 'yes']:

                        lives = 5
                        hints = 2
                        win = False
                        iterations = 0
                        mystery_word = random.choice(MYSTERY_WORD_BANK)

                        print("\n")

                        break

                    elif play_again in ['n', 'no']:
                        sys.exit()
                    else:
                        print(f"{BOLD}{RED}ERROR: '{play_again}' was not a valid response.{RESET} Try again.\n")

        except (WordLengthError, CharTypeError, NotAWordError, InsufficientHintError, APIOfflineError, CreateValidationError) as error:
            print(error)




if __name__ == "__main__":
    main()