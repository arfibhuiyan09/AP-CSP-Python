#12/18/26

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

    return sort_list, start

str_list = []

while True:
    number_appended = input("Enter a number to add to the list, or, press 'q' to quit and run the bubble sorter! ").strip()

    if number_appended in ["q", "Q", "quit", "Quit", "QUIT"]:
        break
    elif number_appended in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]:
        str_list.append(number_appended)
        print(f"your unsorted list currently: {WHITE}{BOLD}{str_list}{RESET}\n")
    else:
        print(f"{BOLD}{RED}Invalid response...{RESET} not appended; please try again!\n")

sort_list = list(map(int, str_list))
sorted_list, start = bubble_sort(sort_list)

# time calculations
end = time.perf_counter()
total = end - start
elapsed_ms = total * 1000


print(f"your sorted list is {BOLD}{GREEN}{sorted_list}!")
print(f"this was done is under {BOLD}{GREEN}{elapsed_ms:.3f} ms!")