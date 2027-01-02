# FOR CLI WORDLE

import requests


class InsufficientHintError(Exception):
    pass

class APIOfflineError(Exception):
    pass

def hint_algorithm(mystery_word, hints, iterations):
    try:
        if hints != 0:
            response = requests.get(
                "https://api.datamuse.com/words",
                params={"sp": mystery_word, "max": 1, "md": "d"},
                timeout=3,
            )
            response.raise_for_status()
            data = response.json()

            if data and "defs" in data[0] and iterations < len(data[0]["defs"]):
                definition = data[0]["defs"][iterations].split("\t")[1]
                print(f"hint: {definition}\n")
            else:
                print("no more definitions available for this word...\n")

            hints -= 1
            iterations += 1
            return hints, iterations

        else:
            raise InsufficientHintError("ERROR: You currently have 0 hints, therefore you are not eligible for a hint.\n")

    except requests.exceptions.RequestException as error:
        raise APIOfflineError("Could not retrieve a hint because the Datamuse API request failed.") from error
