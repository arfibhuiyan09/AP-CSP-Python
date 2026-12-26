"""
The Most Inefficient 2-Function Calculator v1.0.0 // 12/15/26

Changelog:
v1.0.0 - 12/15/26 - Initial release
"""

import random
import time


def number_init():
    print("oka now you have to enter in two number:")
    
    num1 = int(input("enter integer 1: ").strip())
    num2 = int(input("enter integer 2: ").strip())

    return num1, num2

def main():
    while True:
        print("\nHello! Welcome to the best terminal calculator ever!")

        operation = input("what operation do you want to use? ('add' OR 'sub' OR 'q'): ").lower().strip()

        match operation:
            case "add":
                num1, num2 = number_init()
                total = 0

                if num1 < 0 or num2 < 0:
                    print("\nsorry i suck at negative numbers, try to enter positive numbers instead!")
                else:
                    if (num1 + num2) < 0:
                        print("\nsorry i suck at negative numbers, try to enter positive numbers instead!")
                    else:
                        print("\nhm, let me think:\n")
                        while total < (num1 + num2):
                            total += 1
                            print(f"ok so {total-1} + 1 = {total}")

                            time.sleep(random.random())

                        print(f"\nokay i think the answer is {total}!")

            case "sub":
                num1, num2 = number_init()

                if num1 < 0 or num2 < 0:
                    print("\nsorry i suck at negative numbers, try to enter positive numbers instead!")
                else:
                    if (num1 - num2) < 0:
                        print("\nsorry i suck at negative numbers, try to enter positive numbers instead!")
                    else:
                        print("\nhm okay...")

                        count = 1

                        print(f"\nlemme count how much away {num2} is from {num1}:")

                        if (count-1) == (num1 - num2):
                            print(f"\nok {num2} is 0 away from {num1}...\n")
                            time.sleep(3)

                        while count <= (num1 - num2):

                            print(f"ok {num2} + {count} = {num2 + count}")
                            count += 1

                            time.sleep(random.random())
                        print(f"the answer is probably {count-1}!")

            case "q":
                print("oka")
                break

            case _:
                print("?")

        choice = input("press enter to use a different number / operation or 'q' to quit ").lower().strip()

        if choice == "q":
            break



            

main()