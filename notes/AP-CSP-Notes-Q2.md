` to save codebase open source control (ctrl + shift + g) and press commit (ctrl + enter) `

## Table of Contents
- [Booleans & Truth Tables (3.5)](#booleans--truth-tables)
    - [truth table code](#truth-table-code)
- [If-Then-Else Practice (3.6)](#more-if-then-else-practice)
- [Nested If-Then-Else Practice (3.7)](#more-nested-if-else-practice)
- [While Loop Recap (3.8)](#while-loop-recap)
- [Functions (3.9)](#functions)
    - [Code Tracing with Functions](#code-tracing)

---


## Booleans & Truth Tables

#### `boolean` → T/F statements

#### (10/13/26)
##### 3.5

##### `not` → negation/inversion
```py
A = 4+2

if not A > 5:
    print("a") 
else:
    print("b")

# output: since 6>5, this will be True; however, the `not` would inverse it so it would be false, negating the if block and printing "b"   
```
##### `and` → inclusion (X and Y needs to be true for the entire expression to be true)
```py
while True:

    A = int(input("enter num 1: "))
    B = int(input("enter num 2: "))
    C = B
    
    if A == B and A == C:
        print("you assigned A and B the same value")
    else:
        print("you have assigned different values to A and B")

# output: since C = B, the if statement is comparing if A is equal to B **and** if A is equal to B: if they are both equal, the if block will play; else, if they are false, the else block will play.
```
##### `or` → diversion (X or Y needs to be true to be true)
```py
while True:
    
    A = int(input("enter num 1: "))
    B = int(input("enter num 2: "))
    
    if A >= 1000 or B >= 1000:
        print("one (or both) of your numbers are greater than 1000")
    elif A >= 100 or B >= 100:
        print("one (or both) of your numbers are greater than 100")
    elif A >= 10 or B >= 10:
        print("one (or both) of your numbers are greater than 10")
    else:
        print("none of your numbers are greater than 10, 100, or 1000")
        
# output: if A **or** B is greater than 10, 100, or 1000, it will print its respective if else block.
```

## Truth Table(s)
###### AP CSP 3.5
#### not A and B
| A | B | (`not` A) `and` B |
| :--- | :--- | :--- |
| True | True | False |
| False | False | False |
| True | False | False |
| False | True | True |

---
###### (10/06/26)

#### not (A and B)
| A | B | `not` (A `and` B) |
| :--- | :--- | :--- |
| True | True | False |
| False | False | True |
| True | False | True |
| False | True | True |

---

#### (not A) or (not B)
| A | B | (`not` A) | (`not` B) | (`not` A) `or` (`not` B) |
| :--- | :--- | :--- |  :--- | :--- | 
| True | True | False | False | False |
| False | False | True | True | True |
| True | False | False | True | True | 
| False | True | True | False | True |

---
### truth table code

### `and`

```py
"""
A(6,7)
B(4,2)
C(100,1)
D(1,100)
"""

x = int(input("put a value for x"))
y = int(input("put a value for y"))

if x < 6 and y >= 7:
    print("Success!")
else:
    print("failure :(")

"""
output:

A(6,7):
    Since x = 6, and y >= 7, only one of those are True. Since it is bounded by a `and` operator, the entire would evaluate to False; as a result, trigging the else block

B(4,2):
    since x < 6, and y < 7, only one of those are True. Since it is bounded by a `and` operator, the entire would evaluate to False; as a result, trigging the else block

C(100,1):
    since x > 6, and y < 7, both of these are False. Since it is bounded by a `and` operator, the entire would evaluate to False; as a result, trigging the else block

D(1,100):
    since x < 6, and y >= 7, both of these are True. Since it is bounded by a `and` operator, the entire would evaluate to True; as a result, trigging the if block

"""
```

---
### `or`

```py
"""
A(6,7)
B(4,2)
C(100,1)
D(1,100)
"""

x = int(input("put a value for x"))
y = int(input("put a value for y"))

if x < 6 or y >= 7:
    print("Success!")
else:
    print("failure :(")

"""
output:

A(6,7):
    Since x = 6, and y >= 7, only one of those are True. Since it is bounded by a `or` operator, only one of these needs to be True to make the entire expression True. As a result, it is True and triggers the if block.

B(4,2):
    since x < 6, and y < 7, only one of those are True. Since it is bounded by a `or` operator, only one of these needs to be True to make the entire expression True. As a result, it is True and triggers the if block.

C(100,1):
    since x > 6, and y < 7, both of these are False. Since it is bounded by a `or` operator, only one of these needs to be True to make the entire expression True. As a result, it is False and triggers the else block.

D(1,100):
    since x < 6, and y >= 7, both of these are True. Since it is bounded by a `or` operator, only one of these needs to be True to make the entire expression True. As a result, it is True and triggers the if block.

"""
```

## more if-then-else practice
#### 10/27/26
###### AP CSP 3.6

### code 1:

```py
cheese = 2
peanutButter = 7

cheese = cheese + 3 # makes cheese = 5
peanutButter -= 2 # makes peanutButter = 5

if cheese > peanutButter: # 5>5 is false
    print(cheese % 2)
else:
    print(peanutButter % 3) # 5 mod 3 = 2

cheese = 1/(cheese - peanutButter) # nukes the entire code resulting in a runtime error in a zerodivision error

print(peanutButter) # supposed to print 5 but doesnt due to the error

# this code segment prints "2"
```

### code 2:

```py
#fill in the blank

if ___________:
    print("your integer is divisible by 2")

____ _________: 
    print("your integer is divisible by 3")

# ---------------------------------------------------------

# filled in code:

if number % 2 == 0: # if a number n when divided by 2 (denominator) is equal to 0, it is divisible by 2. eg 14 % 2 = 0 is 14/2 = 0 remainder. This makes 14 divisible by 0
    print("your integer is divisible by 2")

elif number % 3 == 0: # if a number n when divided by 3 (denominator) is equal to 0, it is divisible by 3. eg 33 % 3 = 0 is 33/3 = 0 remainder. This makes 33 divisible by 3
    print("your integer is divisible by 3")

```

## more nested if else practice
#### 10/28/26
###### AP CSP 3.7

### code 1:

```py
# Question: what are all of the (x,y) pairs that give each status message?

x = int(input("X: "))
y = int(input("Y: "))
status = "N/A"

if x > 10:
    if y < 15:
        if x == (y + 4):
            status = "Approved"
        else:
            status = "Review"
    else:
        status = "Rejected"
else:
    if x > 5:
        status = "Hold"
    else:
        status = "Denied"

print(status)

# Approved: (18,14)
# Review: (11,6)
# Rejected: (55,55)
# Hold: (7,10)
# Denied: (2,200)
```
### code 2:

```py
"""
A smart home unlocks the door if either a recognized face or a valid code is detected (provided the alarm is not active)

If the alarm is active, and the face is not recognized, access is denied

Otherwise the request is on hold
"""

face_recognized = input("Face recognized (yes/no): ").strip().lower() == "yes"
valid_code = input("Valid Code (yes/no): ").strip().lower() == "yes"
alarm_active = input("Alarm Active (yes/no): ").strip().lower() == "yes"

status = ""

if (face_recognized or valid_code) and not alarm_active:
    status = "Access Granted!"

elif not face_recognized and alarm_active:
    status = "Access Denied..."

else:
    status = "Hold"

print(status)
```

---
##### 10/29/26

### code 3:

```py
"""
A player can join a match if they have a premeium account or enough game credits, provided the server is available.

If the server is unavailable, the player can not join

Otherwise, if the player has a premeium account or enough credits, the player joins

Otherwise, the player is placed on hold.
"""

p_acc = input("Premium account? (yes/no): ").strip().lower() == "yes"
credits = input("Enough credits? (yes/no): ").strip().lower() == "yes"
server_avail = input("Server available? (yes/no): ").strip().lower() == "yes"

status = "Hold"

if not server_avail:
    status = "Access Denied..."

elif p_acc or credits:
    status = "Access Granted!"

print(status)
```

## while loop recap
##### 11/10/26

### Recap:
`while` → repeats code when a certain conditional is `True`

<hr>

### EXAMPLE OF WHILE LOOP BEING USED FOR INPUT VALIDATION

```py

def funfactsfunc(month):
    print(f"oka so you picked {month}:")
    while True:
        choice2 = input("oka so would you like to see your fun fact? (Y/N) ").lower().strip()
        if choice2 == "y":
            ...

        elif choice2 == "n":
            print("oh oka")
            break
        else:
            print(f"--> Error: '{choice2}' is an invalid prompt answer!")

```
### EXAMPLE OF WHILE LOOP BEING USED FOR RUNNING UNTIL FALSE

```py
counter = 0
# EXAMPLE OF WHILE LOOP BEING USED FOR RUNNING UNTIL FALSE

while counter < 30:
    if counter < 10:
        counter += 5
    else:
        counter *= 3

print(counter)
```
### FIND ALL THE ERRORS IN THE CODE:

```py 
grade_arr = [7,0,38,100,105]
counter = 0

while counter <= 5:
    grade_arr[counter] = 99

print("grade_arr") # expected output --> [99, 99, 99, 99, 99]

"""
err_1: runtime error: this array has 4 elements, not five
    - TROUBLESHOOT: make "<= 5" into " < 5" or if you're fancy do " < len(grade_arr)"
err_2: logic error: counter does not increment by one
    - TROUBLESHOOT: just add a "counter += 1" after the "grade_arr[counter] = 99"
err_3: logic error: it prints "grade_arr" not the values of grade_arr
    - TROUBLESHOOT: just remove the quotation marks
"""
```

## functions!
##### 11/30/26

`def` ← keyword to **def**ining a function

```py
# example of a simple code snippet with a function

# Step 2: create an adding function by taking 2 parameters (numbers) and returning the added value 
def add(num1, num2):
    calc_sum = num1 + num2
    return calc_sum

# Step 1: define num1 and num2 to use in the add() function
num1 = int(input("enter the first number to add:"))
num2 = int(input("enter the second number to add:"))

# Step 3: store the value of the returned value of add() in calc_sum
calc_sum = add(num1, num2)

# Step 4: print whatever calc_sum is to the console
print(calc_sum)
```

### Version with a main() function:

```py
def main():
    # Step 2: define num1 and num2 to use in the add() function
    num1 = int(input("enter the first number to add:"))
    num2 = int(input("enter the second number to add:"))

    # Step 4: store the value of the returned value of add() in calc_sum
    calc_sum = add(num1, num2)

    # Step 5: print whatever calc_sum is to the console
    print(calc_sum)

# Step 3: create an adding function by taking 2 parameters (numbers) and returning the added value 
def add(num1, num2):
    calc_sum = num1 + num2
    return calc_sum

# Step 1: explicitly instruct python to run the main() function
main()

```
* tip: its probably best to make a `main()` function to store all the code
    - you must consider the scope of variables if you use a `main()` function since vars in a function can only stay in a function.

## for loops

`for` ← keyword to defining a `for loop` <br>
    
    - this interates INSIDE a list or dict

```py
# example of a for loop from my python project (6/7/26):

def arithmetic():
    arithmeticcount = 0

    for question, answer in arithmetic_dict.items():
        user_input = input(f"{question} ").strip().lower()

        if user_input == answer.lower():
            print("correct")
            arithmeticcount += 1
        else:
            print("no")

    return arithmeticcount

"""
what does it do??
    1st: it defines arithmetriccount to 0
    2nd: for every question and its answer in arithmetic_dict.items(), ask the user the question
    3rd: the code strips all whitespaces on the front and end and converts all the characters to lowercase to help input cleaning
        3rd A: if the user gets the answer correct, print 'correct' and add 1 to arithmetriccount
        3rd B: if the user gets the answer wrong, print 'no'
    4th: return the value of arithmeticcount to the main code (since this is in a function)

"""

```

## Code Tracing:
##### 12/09/26

* what does this code do?

```py
# Code Tracing:

# step 2: gives the user a choice to make: whether to keep or leave the cat and going in their own respective branches
def main():
    print("You walk on the street and see a cat.")
    choice = input("Make a choice: (SAVE or LEAVE) ")
    
    if choice == "SAVE":
        save_branch()
    elif choice == "LEAVE":
        leave_branch()
        
# step 3A: the user saved the cat, named the cat, and is hungry.
def save_branch():
    print("you saved the cat and kept it.")
    name = input("give a name for your cat.")
    print(f"{name} is now purring and hungry.")
    
# step 3B: the user left the cat, and the program calls them a "monster"
def leave_branch():
    print("you left the cat behind, you monster...")
    
# step 1: if the file specifically calls for the main function, it runs main(); skipping it if it is imported to another file
if __name__ == "__main__":
    main()
```

### more complex version of the 1st code:

```py

# step 2: gives the user a choice to make: whether to keep or leave the cat and going in their own respective branches
    # main() also creates a int point var (likely a morality var) that increases if the user saves the cat while inputing the var inside the branch functions

def main():
    print("You walk into a street and see a cat.")
    choice = input("Make a choice (SAVE or LEAVE): ")
    points = 0

    if choice == "SAVE":
        points += 1
        save_branch(points)
    elif choice == "LEAVE":
        leave_branch(points)

# step 3A: the user saved the cat, named the cat, and is hungry; the terminal now asks "what will you do"

def save_branch(points):
    print("You decide to save the cat and keep it")
    name = input("What will you name your cat? ")
    print(name + " is now purring and hungry.")
    choice = input("What will you do? (FEED or ABANDON): ")

    # step 3Ai: if the user feeds the cat, they gain +1 (morality) points and displays "the cat is happy"
    if choice == "FEED":
        points += 1
        print("You feed the cat. The cat is now happy.")
        endgame(points)

    # step 3Aii: if the user abandons the cat, the leave branch is entered with the points var as the parameter
    elif choice == "ABANDON":
        leave_branch(points)

# step 3B: the user left the cat and the program calls them a "monster", entering the endgame function with the points var as the parameter
def leave_branch(points):
    print("You leave the cat behind. You monster.")
    endgame(points)

# step 4: both branches converges to this function, essentially acting as a "morality" function of this user's actions
    # this function initially displays their points using concat after masking the points var to string.
def endgame(points):
    print("You earned " + str(points) + " points this run.")

    # step 4A: if their points were above 1, the console congratulates them
    if points > 1:
        print("You made a bunch of good choices!")
    # step 4B: if their points were exactly 1, the console says they made good, and bad decisons
    elif points == 1:
        print("You made good choices and bad choices.")
    # step 4C: if their points were exactly 0, the console says they made no good choices "How terribly sad."
    elif points == 0:
        print("You made no good choices. How terribly sad.")

# step 1: if the file specifically calls for the main function, it runs main(); skipping it if it is imported to another file
if __name__ == "__main__":
    main()

```

### flowchart:

<img src="misc/12-09-26-diagram.jpg" alt="a horrid flowchart i made in MS paint of the code snippet above :D" width="450">

<br>

`last updated: 12/09/26`