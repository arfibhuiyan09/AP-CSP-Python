import random

"""
Powerball Simulation v1.0.0 // 12/27/26

Changelog:
    v1.0.0 - 12/27/26 - Initial release
"""

won = False
NegativeTicketError = "Son..."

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
            raise Exception(NegativeTicketError)
        break
    except (ValueError, TypeError, Exception):
        print("stop")

for lottery_tickets_counter in range(lottery_ct):
    generated_white_lottery_numbers, generated_red_lottery_number = powerball_lotto_gen()

    if (sorted(generated_white_lottery_numbers) == sorted(powerball_white_lotto_numbers)) and (powerball_red_lotto_number == generated_red_lottery_number):
        won = True
        break
       

    lottery_tickets_counter += 1
if won:
    print(f"You Won in {lottery_tickets_counter} lottery tickets!")
else:
    print("you didnt win :(")