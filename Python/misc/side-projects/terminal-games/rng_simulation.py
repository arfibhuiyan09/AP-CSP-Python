import random
import time

from ansi import BOLD, GREEN, ITALIC, RED, RESET, UNDERLINE, WHITE

"""
RNG Simulation v1.0.2 // 12/23/26

Changelog:
    v1.0.0 - 12/23/26 - Initial release

    v1.0.1 - 12/23/26 - Fixed end-screen multiplier formatting
                      - Moved the roll_tier() function and tiers dictionary outside main()
                      - Removed all references to "qe"

    v1.0.2 - 12/26/26 - Changed the name to stay consistant with the other programs in Terminal-Games/
                      - Revamped the Changelog to match typewriter.py for consistancy across the Repo
"""

def roll_tier(min_mult, max_mult):
    new_multiplier = round(random.uniform(min_mult, max_mult),2)

    return new_multiplier

tiers = {
    1: {"cost": 50, "min_mult": 1.2, "max_mult": 2.5},
    2: {"cost": 150, "min_mult": 1.8, "max_mult": 4.5},
    3: {"cost": 500, "min_mult": 3.0, "max_mult": 7.5},
    4: {"cost": 1_500, "min_mult": 5.0, "max_mult": 12.5},
    5: {"cost": 5_000, "min_mult": 9.0, "max_mult": 22.5},
    6: {"cost": 15_000, "min_mult": 15.0, "max_mult": 45.0},
    7: {"cost": 50_000, "min_mult": 30.0, "max_mult": 90.0},
    8: {"cost": 150_000, "min_mult": 60.0, "max_mult": 175.0},
    9: {"cost": 500_000, "min_mult": 125.0, "max_mult": 375.0},
    10: {"cost": 2_000_000, "min_mult": 300.0, "max_mult": 1_000.0},
}


def main():

    changelog_choice = input("Would you like to see the changelog? ('y'/'n'): ").strip().lower()
    if changelog_choice in ["y", "yes"]:
        print(__doc__)

    money = 0
    total_earned = 0
    MONEY_TARGET = 100_000_000
    PASSIVE_TIME_SCALE = 100
    multiplier = 1
    roll_counter = 0
    tier_purchase_counts = {tier: 0 for tier in range(1, 11)}
    loop_counter = 0
    win = False

    choice = input("Hello! Welcome to my program! would you like to read a tutorial? if not press any key. ('tutorial'): ").lower().strip()

    if choice in ["tutorial", "tut"]:

        tut_seq = [
        f"\nOkay, so you will start the game with {BOLD}{WHITE}$0.{RESET}",
        f"Your goal is to reach {BOLD}{GREEN}$100,000,000.{RESET}",
        f"That is a lot of money, so {BOLD}{WHITE}you can buy crates containing differing multipliers to progress faster.{RESET}",
        f"Each 'z' press adds $1 at first, and {BOLD}{WHITE}increases as your multiplier grows.{RESET}",
        f"Pressing 'r' lets you pick a tier to roll from; {BOLD}{WHITE}lower tiers give smaller multiplier gains.{RESET}",
        "Pressing 'q' lets you quit the game whenever you want.",
        f"Passive income uses a {BOLD}{WHITE}{PASSIVE_TIME_SCALE}x game clock{RESET}, so each real second counts as {PASSIVE_TIME_SCALE} seconds for passive earnings.",
        "Your time is tracked so the game can generate an overview once you hit $100,000,000.",
        "That should cover it, good luck!",
    ]

        for i in tut_seq:
            print(i)

            time.sleep(2.5)

    # initialises the starting time for the income tracking to work
    last_income = time.monotonic()

    # starts stopwatch
    start = time.monotonic()

    while not win:
        choice = input("What will you do? ('z', 'r', 'q', 'legend'): ").strip().lower()
        if choice in {"z", "r", "q", "legend"}:
            loop_counter += 1

        # logs the time right now
        now = time.monotonic()

        # Scale real elapsed time to advance passive income faster.
        elapsed_game_seconds = (now - last_income) * PASSIVE_TIME_SCALE

        # credits the income for elapsed time
        passive_income = elapsed_game_seconds * (multiplier / 2)

        # adds money
        money += passive_income
        total_earned += passive_income
        
        # moves the checkpoint to the current time so the next calculation counts only newly elapsed time.
        last_income = now

        match choice:
            case "z":
                money += multiplier
                total_earned += multiplier
            case "r":
                for tier, stats in tiers.items():
                    print(f"Tier {tier} costs {stats["cost"]}")
                    print(f"Multiplier: {stats["min_mult"]}x - {stats["max_mult"]}x")

                while True:
                    tier_select = input("\nSelect a tier number (1-10) or press 'q' to exit: ").strip().lower()

                    if tier_select in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]:
                        stats = tiers[int(tier_select)]

                        if money >= stats["cost"]:
                            multiplier += roll_tier(stats["min_mult"], stats["max_mult"])
                            money -= stats["cost"]
                            roll_counter += 1
                            tier_purchase_counts[int(tier_select)] += 1
                            break
                        else:
                            print(f"{BOLD}{ITALIC}{UNDERLINE}{RED}Insufficient Funds... {RESET} You currently have {BOLD}{RED}${round(money,2)} out of {stats["cost"]}{RESET}, try again!\n")
                    elif tier_select == "q":
                        break
                    else:
                        print(f"{BOLD}{ITALIC}{UNDERLINE}{RED}Invalid response{RESET}, try again!\n")
            case "q":
                confirm_exit = input("Are you sure you want to leave? ('y'/'n'): ").strip().lower()
                if confirm_exit in {"y", "yes"}:
                    final_confirmation = input("Type 'exit' to confirm leaving: ").strip().lower()
                    if final_confirmation == "exit":
                        break
                print("Exit cancelled.")
            case "legend":
                print(
                    "TL;DR Controls:\n"
                    "- 'z': Earn money (starts at $1, scales with multiplier)\n"
                    "- 'r': Choose a tier to roll a multiplier (lower tiers = smaller boosts)\n"
                    "- 'q': Quit the game anytime"
                )
         
            case _:
                print(f"{BOLD}{ITALIC}{UNDERLINE}{RED}Invalid response{RESET}, try again!\n")

        if money < MONEY_TARGET:
            print(f"you now have {BOLD}{GREEN}${round(money,2)}{RESET}, a multiplier of {BOLD}{GREEN}{round(multiplier,2)}x{RESET}, and earning money at a rate of {BOLD}{GREEN}${round(multiplier * PASSIVE_TIME_SCALE / 2,2)} per real second passively ({PASSIVE_TIME_SCALE}x game speed)!{RESET}\n")
        else:
            # ends stopwatch
            end = time.monotonic()

            # stopwatch calculations
            elapsed_seconds = end - start
            total_elapsed_time = round(elapsed_seconds, 2)
            average_earnings_per_second = total_earned / elapsed_seconds
            minutes = int(total_elapsed_time // 60)
            seconds = round(total_elapsed_time % 60, 2)

            win = True

    if win:
        print("Wow, you actually got $100,000,000, GG.")
        print(f"it took you {BOLD}{WHITE}{minutes}m, {seconds}s (or ~{total_elapsed_time} seconds){RESET} to beat the game.")
        time.sleep(3)
        overview = input("Do you want to see your other stats? ('y' OR 'n'): ").lower().strip()

        if overview in ["y", "yes"]:
            print(f"{BOLD}{GREEN}\nTotal gross earnings: {BOLD}{WHITE}${round(total_earned, 2)}{RESET}")
            print(f"{BOLD}{GREEN}Total while-loop iterations: {BOLD}{WHITE}{loop_counter}{RESET}")
            print(f"{BOLD}{GREEN}Total tiers purchased: {BOLD}{WHITE}{roll_counter}{RESET}")
            for tier, count in tier_purchase_counts.items():
                print(f"{BOLD}{GREEN}Tier {tier} crates bought: {BOLD}{WHITE}{count}{RESET}")
            print(f"{BOLD}{GREEN}Average money earned per second: {BOLD}{WHITE}${round(average_earnings_per_second, 2)}{RESET}")
            print(f"{BOLD}{GREEN}Final money amount: {BOLD}{WHITE}${round(money, 2)}{RESET}")
            print(f"{BOLD}{GREEN}Final multiplier: {BOLD}{WHITE}{round(multiplier, 2)}x{RESET}")
            print(f"{BOLD}{GREEN}Final passive-income rate: {BOLD}{WHITE}${round(multiplier * PASSIVE_TIME_SCALE / 2, 2)} per real second{RESET}")
    else:
        print(f"\n {BOLD}Maybe next time...{RESET} here's your stats:\n")
        print(f"{BOLD}{GREEN}\nTotal gross earnings: {BOLD}{WHITE}${round(total_earned, 2)}{RESET}")
        print(f"{BOLD}{GREEN}Total while-loop iterations: {BOLD}{WHITE}{loop_counter}{RESET}")
        print(f"{BOLD}{GREEN}Total tiers purchased: {BOLD}{WHITE}{roll_counter}{RESET}")
        for tier, count in tier_purchase_counts.items():
            print(f"{BOLD}{GREEN}Tier {tier} crates bought: {BOLD}{WHITE}{count}{RESET}")
        print(f"{BOLD}{GREEN}Average money earned per second: {BOLD}{WHITE}$N/A{RESET}")
        print(f"{BOLD}{GREEN}Final money amount: {BOLD}{WHITE}${round(money, 2)}{RESET}")
        print(f"{BOLD}{GREEN}Final multiplier: {BOLD}{WHITE}{round(multiplier, 2)}x{RESET}")
        print(f"{BOLD}{GREEN}Final passive-income rate: {BOLD}{WHITE}${round(multiplier * PASSIVE_TIME_SCALE / 2, 2)} per real second{RESET}")
                    





main() 