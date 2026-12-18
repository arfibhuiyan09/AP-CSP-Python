#12/18/26

import sys
import time

#-----------ANSI------------
BOLD = '\033[1m'
WHITE = '\033[37m'
RED = '\033[31m'
GREEN = '\033[32m'
RESET = '\033[0m'


def bubble_sort(sort_list):
    start = time.perf_counter()
    not_sorted = True

    while not_sorted:
        not_sorted = False

        for index in range(len(sort_list) - 1):
            if sort_list[index] <= sort_list[index + 1]:
                pass
            else:
                sort_list[index], sort_list[index+1] = sort_list[index+1], sort_list[index]
                not_sorted = True

    end = time.perf_counter()
    return sort_list, start, end

def main():
    while True:
        str_list = []

        while True:
            number_appended = input("Enter a number to add to the list, or, press 'q' to quit and run the bubble sorter! ").strip()

            if number_appended in ["q", "Q", "quit", "Quit", "QUIT"]:

                if len(str_list) == 0:
                    print(f"{BOLD}{RED}ERROR: str_list is an empty list...{RESET} populate it with integers!\n")
                else:
                    break
            elif number_appended.isdigit():
                str_list.append(number_appended)
                print(f"your unsorted list currently: {WHITE}{BOLD}{str_list}{RESET}\n")
            else:
                print(f"{BOLD}{RED}ERROR: Invalid response...{RESET} not appended; please try again!\n")

        sort_list = list(map(int, str_list))
        sorted_list, start, end = bubble_sort(sort_list)

        # time calculations
        total = end - start
        elapsed_ms = total * 1000


        print(f"your sorted list is {BOLD}{GREEN}{sorted_list}!")
        print(f"this was done in under {elapsed_ms:.3f} ms!{RESET}\n")

        while True:
            replay = input("Would you like to try again? ('y' OR 'n') ").lower().strip()

            if replay in ["y", "yes"]:
                break
            elif replay in ["n", "no"]:
                print("oka")
                sys.exit()
            else:
                print(f"{BOLD}{RED}Invalid response...{RESET} try again!\n")

main()