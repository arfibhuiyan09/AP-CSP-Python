import os
from pathlib import Path

while True:

    file_mode = input("Do you want to read, write, append or remove a file? Or quit? ('r' OR 'w' OR 'a' OR 're' OR 'q'): ").lower().strip()

    is_done = False

    if file_mode in ["w", "a", "r"]:

        file_name = input("Which file would you like to edit? ").strip()
        
        # Finds the exact folder where this .py file lives
        script_folder = Path(__file__).parent
        file_path = script_folder / file_name

        try:
            while not is_done:
                with open(file_path, file_mode) as file:

                    if file_mode in ["w", "a"]:

                        text = input("Start Writing: ")

                        file.write(f"{text}\n")

                        is_done = True

                    else:
                        print(f"\n{file.read()}")

                        is_done = True
                    
        except FileNotFoundError:
            print(f"'{file_name}' was not found:(")

    elif file_mode == "re":
        file_remove = input("Which file do you want to remove? ").strip()

        script_folder = Path(__file__).parent
        file_path = script_folder / file_remove

        try:
            os.remove(f"{file_path}")

            is_done = True

        except FileNotFoundError:
            print("The file does not exist.")
        except PermissionError:
            print("Permission denied: unable to delete the file.")

    elif file_mode == "q":
        print("oka")
        break

    else:
        print(f"'{file_mode}' is not a valid option. Try again.")

    if is_done:
        print("The file is closed.\n")

