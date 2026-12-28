import random
import time

from ansi import BOLD, GREEN, RED, RESET, WHITE

"""
Powerball Simulation v1.0.0 // 12/27/26

PERFORMANCE:
    - On a CPU such as the Intel Core Ultra 7 265F
            - this runs about 471,000 tickets per second
    - On a CPU such as the GitHub Cloud 2-core CPU
            - this runs about 140,000 tickets per second

Changelog:
    v1.0.0 - 12/27/26 - Initial release
    
    v1.0.1 - 12/28/26 - Fixed the most critical bug that accurately rolls numbers to give the same odds of actually winning the Florida Powerball Grand Prize
                      - Fixed the input validation error for putting a negative number in the amount of lotto tickets by creating a class to define a exception 'NegativeTicketError' via raise

    v1.1.0 - 12/28/26 - Added a stopwatch and ANSI formatting
"""

# to define a specific error to catch with "except"
class NegativeTicketError(Exception):
    pass

won = False

def powerball_lotto_gen():
    red_lotto_number = []

    lotto_numbers = random.sample(range(1, 70), 5)
    red_lotto_number.append(random.randint(1,26))

    return lotto_numbers, red_lotto_number

powerball_white_lotto_numbers, powerball_red_lotto_number  = powerball_lotto_gen()

while True:
    try:
        lottery_ct = int(input("How much powerball lotto tickets would you like to buy? (INT ONLY) ").strip())
        if lottery_ct < 0:
            raise NegativeTicketError(f"{BOLD}{RED}Ticket count cannot be negative.{RESET}")
        break
    except ValueError:
        print(f"{BOLD}{RED}Please enter a whole number.{RESET}")
    except NegativeTicketError as error:
        print(error)

start_time = time.perf_counter()
for lottery_tickets_counter in range(lottery_ct):
    generated_white_lottery_numbers, generated_red_lottery_number = powerball_lotto_gen()

    if (sorted(generated_white_lottery_numbers) == sorted(powerball_white_lotto_numbers)) and (powerball_red_lotto_number == generated_red_lottery_number):
        won = True
        break
       

    lottery_tickets_counter += 1
if won:
    print(f"You Won in {BOLD}{GREEN}{lottery_tickets_counter}{RESET} lottery tickets!")

    elapsed_time = time.perf_counter() - start_time
    print(f"You got the winning ticket after {BOLD}{GREEN}{elapsed_time:.2f} seconds{RESET}")

    money_spent = 2*lottery_tickets_counter
    POWERBALL_JACKPOT = 128_000_000
    print(f"You also spend about {BOLD}{WHITE}${round(money_spent,2)}{RESET} with a net earning of {BOLD}{GREEN}{round(POWERBALL_JACKPOT-money_spent,2)}{RESET} (before taxes).")
else:
    print("you didnt win :(")