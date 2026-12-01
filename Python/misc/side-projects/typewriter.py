import sys
import time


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
        - Note: Entering text or any number outside this list will trigger an error 
            and prompt you to start over.

        4. Repeat or Exit:
        - After the animation finishes, enter 'y' or 'yes' to animate a new word, 
            or 'n' or 'no' to exit the script.

    (NEW 12/01/26)
        - This script now allows users to change the speec of the typewriter from a pre-selected menu.
        - This script also has robust input validations, ensuring the program does not easily crash.
    """

def effect(word, anim_speed):

    try:
        anim_speed_val = speed(anim_speed)
        delay = float(anim_speed_val)
        
        if delay < 0:
            raise ValueError("Delay cannot be negative")

        print()
        for char in word:
            print(char, end="", flush=True)
            time.sleep(delay)

        return True

    except ValueError:
        print(f"ERROR 422: '{anim_speed}' is not a valid positive number. Please try again.\n")
        return False
    except TypeError:
        print(f"ERROR 404: '{anim_speed}' was not a valid option. Please try again.\n")
        return False

    return True

def speed(anim_speed):
    SPEED_DICT = {
        160: 0.075,
        200: 0.06,
        240: 0.05,
        280: 0.0429,
        320: 0.0375
    }

    anim_speed_val = SPEED_DICT.get(anim_speed)

    return anim_speed_val

while True:
    try:
        docstring = input("Do you want to see the documentation for this script? (y/n) ").lower().strip()

        if docstring in ["yes", "y"]:
            print(my_program.__doc__) 

        word = input("What word do you want to be animated in a typewriter style? ")
        anim_speed = int(input("How fast do you want the animation to be in WPM? ('160', '200', '240', '280', '320') ").strip())


        completion_status = effect(word, anim_speed)
        
        if completion_status: 
            while True:
                choice = input("\n\nDo you want to try again with a different word? (y/n) ").lower().strip()
    
                if choice in ["y", "yes"]:
                    break
                elif choice in ["n", "no"]:
                    print("oka")
                    sys.exit()
                else:
                    print(f"ERROR 404: '{choice}' was an invalid choice! Try again.\n")
    except ValueError:
            print("ERROR 400: you typed in a string when the program expected a integer. Try again.\n")
