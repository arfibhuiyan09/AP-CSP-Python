"""
CLI-Wordle v1.0.1 // 12/30/26

Changelog:
    v1.0.0 - 12/30/26 - Initial release

    v1.0.1 - 12/30/26 - Fixed bugs regarding crashing when offline
                            - Added flags (api_online, is_valid) to guide the code to specific sections
                            - Wrapped a try-except block around the API request to verify words incase connection ceases midway through
                      - Added comments around 'hard-to-understand' blocks of code
    
    v1.1.0 - 12/30/26 - Added a modular API hint system (imports/hints.py) using Datamuse definitions
                      - Filtered startup API words by frequency (md=f > 5.0) to remove obscure words
                      - Added 'create' mode to let players set a custom mystery word
                      - Refactored input checks into a reusable input_validation() function and consolidated exception handling

"""

import random
import sys

import requests
from imports.hints import APIOfflineError, InsufficientHintError, hint_algorithm


class WordLengthError(Exception):
    pass

class CharTypeError(Exception):
    pass

class NotAWordError(Exception):
    pass


win = False
lives = 5
hints = 2
iterations = 0

def input_validation(answer):

    if len(answer) != 5:
    
        if len(answer) > 5:
            noun = "more than"
        else:
            noun = "less than"

        raise WordLengthError(f"ERROR: You can not enter a word that has {noun} 5 letters. Try again!\n")

    if not answer.isalpha():
        raise CharTypeError("ERROR: You can not enter a word that has non-letter characters. Try again!\n")

try:
    # gets 1000 words from datamuse to put it in the WORDS list
    response = requests.get(
        "https://api.datamuse.com/words",
        params={"sp": "?????", "max": 1000, "md": "f"},
        timeout=3,
    )
    response.raise_for_status()
    data = response.json()

    # puts words from datamuse in WORDS[] lowercased, if the words are strictly letters, and if they are somewhat common
    WORDS = []
    for entry in data:
        if (entry["word"].isalpha() and "tags" in entry) and (float(entry["tags"][0].split(":")[1]) > 5.0):
            WORDS.append(entry["word"].lower())

    api_online = True
    print("Connected to the Datamuse Word API ✅\n")

# if theres no internet, or the server is offline, use the preset WORDS list
except requests.exceptions.RequestException:
    print("Could not reach the Datamuse Word API ❌; using the default word list.")
    api_online = False

    WORDS = [
        "about", "above", "actor", "acute", "admit", "adopt", "adult", "after", "again", "agent",
        "agree", "ahead", "alarm", "album", "alert", "alike", "alive", "allow", "alone", "along",
        "alter", "among", "anger", "angle", "angry", "apart", "apple", "apply", "arena", "argue",
        "arise", "array", "aside", "asset", "audio", "audit", "avoid", "award", "aware", "badly",
        "baker", "bases", "basic", "basis", "beach", "began", "begin", "begun", "being", "below",
        "bench", "berry", "birth", "black", "blade", "blame", "blank", "blast", "blend", "bless",
        "blind", "block", "blood", "board", "boast", "bonus", "boost", "booth", "bound", "brain",
        "brand", "brave", "bread", "break", "breed", "brief", "bring", "broad", "broke", "brown",
        "brush", "build", "built", "burst", "buyer", "cabin", "cable", "canal", "candy", "carry",
        "catch", "cause", "chain", "chair", "chart", "chase", "cheap", "check", "chest", "chief",
        "child", "china", "chose", "civil", "claim", "class", "clean", "clear", "click", "cliff",
        "climb", "clock", "close", "cloud", "coach", "coast", "color", "couch", "could", "count",
        "court", "cover", "craft", "crash", "crazy", "cream", "crime", "cross", "crowd", "crown",
        "curve", "cycle", "daily", "dance", "dated", "dealt", "death", "debut", "delay", "depth",
        "diary", "dirty", "doubt", "dozen", "draft", "drama", "drawn", "dream", "dress", "drill",
        "drink", "drive", "drove", "eager", "early", "earth", "eight", "elder", "elect", "elite",
        "empty", "enemy", "enjoy", "enter", "entry", "equal", "error", "event", "every", "exact",
        "exist", "extra", "faith", "false", "fancy", "fault", "favor", "feast", "fiber", "field",
        "fifth", "fifty", "fight", "final", "first", "flame", "flash", "fleet", "flesh", "float",
        "flood", "floor", "flour", "focus", "force", "forth", "forum", "found", "frame", "fresh",
        "front", "fruit", "fully", "funny", "giant", "given", "glass", "globe", "going", "grace",
        "grade", "grand", "grant", "grass", "grave", "great", "green", "greet", "gross", "group",
        "grown", "guard", "guess", "guest", "guide", "habit", "happy", "harsh", "heart", "heavy",
        "hence", "horse", "hotel", "house", "human", "ideal", "image", "imply", "index", "inner",
        "input", "issue", "joint", "judge", "juice", "known", "label", "large", "laser", "later",
        "laugh", "layer", "learn", "lease", "least", "leave", "legal", "lemon", "level", "light",
        "limit", "local", "logic", "loose", "lower", "lucky", "lunch", "lying", "magic", "major",
        "maker", "march", "match", "maybe", "mayor", "meant", "medal", "media", "metal", "meter",
        "might", "minor", "minus", "mixed", "model", "money", "month", "moral", "motor", "mount",
        "mouse", "mouth", "movie", "music", "needs", "nerve", "never", "newly", "night", "noise",
        "north", "noted", "novel", "nurse", "occur", "ocean", "offer", "often", "onion", "opera",
        "order", "other", "ought", "outer", "owner", "paint", "panel", "paper", "party", "peace",
        "phase", "phone", "photo", "piano", "piece", "pilot", "pitch", "place", "plain", "plane",
        "plant", "plate", "point", "pound", "power", "press", "price", "pride", "prime", "print",
        "prior", "prize", "proof", "proud", "prove", "queen", "quick", "quiet", "quite", "quote",
        "radio", "raise", "range", "rapid", "ratio", "reach", "react", "ready", "refer", "relax",
        "reply", "right", "river", "robin", "rough", "round", "route", "royal", "rural", "scale",
        "scene", "scope", "score", "sense", "serve", "seven", "shade", "shake", "shall", "shape",
        "share", "sharp", "sheet", "shelf", "shell", "shift", "shine", "shirt", "shock", "shoot",
        "short", "shown", "sight", "since", "sixth", "sixty", "sized", "skill", "sleep", "slide",
        "small", "smart", "smile", "smith", "smoke", "solid", "solve", "sorry", "sound", "south",
        "space", "spare", "speak", "speed", "spend", "spent", "split", "spoke", "sport", "staff",
        "stage", "stake", "stand", "start", "state", "steam", "steel", "stick", "still", "stock",
        "stone", "stood", "store", "storm", "story", "strip", "stuck", "study", "stuff", "style",
        "sugar", "suite", "super", "sweet", "table", "taken", "taste", "taxes", "teach", "teeth",
        "thank", "theft", "their", "theme", "there", "these", "thick", "thing", "think", "third",
        "those", "three", "threw", "throw", "tight", "times", "tired", "title", "today", "topic",
        "total", "touch", "tough", "tower", "track", "trade", "train", "treat", "trend", "trial",
        "tribe", "trick", "tried", "tries", "truck", "truly", "trust", "truth", "twice", "under",
        "union", "unity", "until", "upper", "upset", "urban", "usage", "usual", "valid", "value",
        "video", "virus", "visit", "vital", "voice", "waste", "watch", "water", "wheel", "where",
        "which", "while", "white", "whole", "whose", "woman", "women", "world", "worry", "worse",
        "worst", "worth", "would", "wound", "write", "wrong", "wrote", "yield", "young", "youth"
    ]


def main(win, lives, hints, iterations):

    mystery_word = random.choice(WORDS)
    # mystery_word = "would"

    while not win:
        feedback_list = ["⬛", "⬛", "⬛", "⬛", "⬛"]

        try:
            prompt = (
                f"Guess the 5-letter word ({lives} lives left | "
                f"type hint for a clue, remaining hints available: {hints} | "
                "or type create if you want to create your own wordle): "
            )

            answer = input(prompt).lower().strip()

            # HINT

            if answer in ("h", "hint", "clue"):
                hints, iterations = hint_algorithm(mystery_word, hints, iterations)
                continue

            if answer in ("c", "create"):
                mystery_word = input("What do you want the word to be? ").lower().strip()
                input_validation(mystery_word)
                continue

            input_validation(answer)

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
                    is_valid = answer in WORDS
            # if the API is offline (eg. can't recieve and send data), use the preset WORDS list to verify words
            else:
                is_valid = answer in WORDS

            # if the word isn't valid, it's not a real world.
            if not is_valid:
                raise NotAWordError(f"ERROR: You must enter in a real english word, not '{answer}'. Try again!\n")
            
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

                print(f"You Won! the answer was {mystery_word}! You got it in {tries} {word}.")
                win = True
            else:
                lives -= 1

            if lives == 0 and not win:

                while True:
                    play_again = input(f"You Lost... the answer was {mystery_word}... Would you like to try again? (y/n) ").lower().strip()
                    if play_again in ['y', 'yes']:

                        lives = 5
                        hints = 2
                        win = False

                        main(win, lives, hints)

                        return
                    elif play_again in ['n', 'no']:
                        sys.exit()
                    else:
                        print(f"ERROR: '{play_again}' was not a valid response. Try again.\n")

        except (WordLengthError, CharTypeError, NotAWordError, InsufficientHintError, APIOfflineError) as error:
            print(error)




if __name__ == "__main__":
    main(win, lives, hints, iterations)