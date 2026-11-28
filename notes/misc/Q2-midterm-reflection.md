Objective: explain **briefly** how I solved each question and if I got i wrong explain in **depth** why i got it wrong and how to improve.
<hr>

## Question 1:
```
A company that develops educational software wants to assemble a collaborative team of developers from a variety of professional and cultural backgrounds. Which of the following is NOT considered a benefit of assembling such a team?

A) Collaboration that includes diverse backgrounds and perspectives can eliminate the need for software testing.

B) Collaboration that includes diverse backgrounds and perspectives can help the team anticipate the needs of a variety of software users.

C) Collaboration that includes diverse backgrounds and perspectives can help the team avoid bias.

D) Collaboration that includes diverse backgrounds and perspectives can reflect the strengths of the individual team members.
```
**my answer:** `A` <br>
**correct answer:** `A`<br>
**Rationale:**
```
I picked A since the question explicitly states which of the following is NOT considered a benefit.

A states that collaborations completetly eliminate software-testing, which is majorly note true as
logic errors can happen, even with a very diverse group of programmers. Therefore, A is most likely the answer.

B states that collaborations can help manage users, which is false-ish? but it is so indirect it should not be 
the answer.

C states that collaborations can help teams avoid bias in code, which is true as collaborations can prevent
software blind spots from forming or make the team make sharper decisions. However, we are NOT looking for
a benefit; this describes a benefit, therefore, C is not the answer.

D states that collaboration can reflect the strengths of individuals, which is true as having a variety of backgrounds represented on a team can result in the team to make use of the different advantages of individual team members. As a result, D is likely not the answer

leaving A as the only viable option.
```

<hr>

## Question 2:
```
A student is creating an application that allows customers to order food for delivery from a local restaurant. Which of the following is LEAST likely to be an input provided by a customer using the application?

A) The address where the order should be delivered

B) The cost of a food item currently available for order

C) The credit card or payment information for the purchaser

D) The name of a food item to be included in the delivery
```
**my answer:** `B` <br>
**correct answer:** `B`<br>
**Rationale:**
```
I picked B since it is the only one among the answer choices that makes intuitive sense:
A talks about the user inputting the address where the order should be delivered which is required to engage
in online delivery, making A not the answer; C talks about the user inputting the credit card for payment, 
which is once again required, making C not the answer; and D talks about the user inputting the name of the 
food item for delivery, which is—like the others—a required element for online delivery.

Therefore leaving B as the only viable option.
```

<hr>

## Question 3:
```
In the following code segment, `score` and `penalty` are initially positive integers.
The code segment is intended to reduce the value of `score` by `penalty`.
However, if doing so would cause `score` to be negative, `score` should be assigned the value `0`.

For example, if `score` is `20` and `penalty` is `5`, the code segment should set `score` to `15`.
If `score` is `20` and `penalty` is `30`, `score` should be set to `0`.

The code segment does not work as intended.

Line 1: IF (score - penalty < 0)
Line 2: {
Line 3:    score ← score - penalty
Line 4: }
Line 5: ELSE
Line 6: {
Line 7:    score ← 0
Line 8: }

Which of the following changes can be made so that the code segment works as intended?

A) Changing line 1 to IF(score < 0)

B) Changing line 1 to IF(score + penalty < 0)

C) Changing line 7 to score ← score + penalty

D) Interchanging lines 3 and 7
```
**my answer:** `D` <br>
**correct answer:** `D`<br>
**Rationale:**
```
I picked D as a result of executing test-case scenarios: the given test case, score = 20 and penalty = 5, 
can be used to diagnose the bug within the code. Following the code, if score = 20, the first if block should
be false since 20-5 = 15 ≮ 0. The else codeblock then sets the score to 0. I can see that when (score - penalty)
was greater than 0, it set score to 0; else, if (score - penalty) is less than 0, it get score to (score - penalty).
This means that the logic for these two codeblocks was switched around. suggesting that interchanging
lines 3 and 7 should fix the code.

Therefore leaving D as the only viable option.
```

<hr>

## Question 4:
```
The following procedure is intended to return `true` if the list of numbers `myList` contains only positive 
numbers and is intended to return `false` otherwise. The procedure does not work as intended.

```text
PROCEDURE allPositive(myList)
{
    index ← 1
    len ← LENGTH(myList)
    REPEAT len TIMES
    {
        IF (myList[index] > 0)
        {
            RETURN(true)
        }
        index ← index + 1
    }
    RETURN(false)
}

For which of the following contents of myList does the procedure NOT return the intended result?

A) [-3, -2, -1]

B) [-2, -1, 0]

C) [-1, 0, 1]

D) [1, 2, 3]
```
**my answer:** `C` <br>
**correct answer:** `C`<br>
**Rationale:**
```
Similarly to Question 3, I solved this question using test cases (in this context, from the lists). 
The question wants a test case where the code does NOT work. To do that, I had to try every list to see
which one broke the code.

test case A) everything here is negative numbers, therefore, processing it through the procedure would make the he procedure then returns false as intended.
```

## Question 5:
```
A computer program uses 3 bits to represent integers. When the program adds the decimal
(base 10) numbers 5 and 3, the result is 0. Which of the following is the best explanation
for the result?

A) An overflow error occurred.

B) round-off error occurred.

C) The result was affected by lossy data compression.

D) The result was approximated by a floating-point representation.
```
**my answer:** `A` <br>
**correct answer:** `A`<br>
**Rationale:**
```
I mainly solved this question by using my knowledge of binary and decimal: 3 bits can store at MAX 8 in decimal.
Therefore, for any integer k where k > 8, it would cause a overflow error to occur in the domain of 3 bits.

Therefore leaving A as the only viable option.
```

## Question 6:
```
A binary number is to be transformed by appending three 0s to the end of the number.
For example, 11101 is transformed to 11101000.

Which of the following correctly describes the relationship between the transformed
number and the original number?

A) The transformed number is 3 times the value of the original number.

B) The transformed number is 4 times the value of the original number.

C) The transformed number is 8 times the value of the original number.

D)The transformed number is 1,000 times the value of the original number.
```
**my answer:** `C` <br>
**correct answer:** `C`<br>
**Rationale:**
```
Similarlly to Question 5, i used my knowledge of binary and decimal to know that when
a zero is appended to a binary number, it multiplys the binary value by a factor of 2^n
where n is the number of zeros appended.

In this case, since theres 3 zeros appended, it will be multiplied by 2^3, which is 8

Therefore leaving C as the only viable option.
```

## Question 7:
```
A video game character can face toward one of four directions: north, south, east, and west.
Each direction is stored in memory as a sequence of four bits. A new version of the game is
created in which the character can face toward one of eight directions, adding northwest,
northeast, southwest, and southeast to the original four possibilities.
Which of the following statements is true about how the eight directions must be stored in memory?

A) Four bits are not enough to store the eight directions. Five bits are needed for the new version of the game.

B) Four bits are not enough to store the eight directions. Eight bits are needed for the new version of the game.

C) Four bits are not enough to store the eight directions. Sixteen bits are needed for the new version of the game.

D) Four bits are enough to store the eight directions.
```
**my answer:** `B` <br>
**correct answer:** `D`<br>
**Rationale:**
```
For this question, I assumed that one direction was notated as a singular bit; this made me have the false conclusion
that if 1D = 1b, 8D = 8b. Therefore, B would be the answer...

In hindsight, when the prompt said "stored in memory as a sequence of four bits", they meant 4 bits total:
4 bits can store 15 decmial; this means that 8 directions (decimal) could easily fit inside 4 bits.

I can improve at this specific skill by remembering the base 2 formula (2^n) and check if they all fit before making decisions.

Thus, leaving the answer as D and not B.
```

## Question 8:
```
Which of the following are true statements about the use of lossy compression on a multimedia file?

I    A multimedia file can be made much smaller than its original version by
     applying lossy compression.

II   A multimedia file can be repeatedly compressed and decompressed using a
      lossy algorithm without a change in quality.

III  The original version of a multimedia file can be restored from its lossy-compressed version.


A) I only

B) I and III only

C) II and III only

D) I, II, and III
```
**my answer:** `A` <br>
**correct answer:** `A`<br>
**Rationale:**
```
Lossy compression is defined as a file compression algorithm that **removes** unnoticable data. 

Therefore, it can not be II, and it can not be III; this leaves I, A as the only viable option
```

## Question 9:
```
Directions: The question or incomplete statement below is followed by four suggested answers or completions. 
Select the one that is best in each case.

Digital images are often represented by the red, green, and blue values (an RGB triplet)
of each individual pixel in the image. A photographer is manipulating a digital image and
overwriting the original image. Which of the following describes a lossless transformation
of the digital image?

A) Compressing the image in a way that may lose information but will suffer only a small loss of image quality.

B) Creating the gray scale of an image by averaging the amounts of red, green, and blue in each pixel and assigning
this new value to the corresponding pixel in the new image. The new value of each pixel represents a shade of gray,
ranging from white to black.

C) Creating the negative of an image by creating a new RGB triplet for each pixel in which each value
is calculated by subtracting the original value from 255. The negative of an image is reversed from
the original; light areas appear dark, and colors are reversed.

D) Modifying part of the image by taking the pixels in one part of the picture and copying them
to the pixels in another part of the picture.
```
**my answer:** `C` <br>
**correct answer:** `C`<br>
**Rationale:**
```
To make a lossless transformation of the digital image, it has to be **reversible**

C is the only option that mentions reversibility. Additionally, all the other algorithms are lossy.

Therefore, C is the only viable option
```

## Question 10:
```
Consider the following code segment, which uses the variables r, s, and t.

r ← 1

s ← 2

t ← 3

r ← s

s ← t

DISPLAY (r)

DISPLAY (s)

What is displayed as a result of running the code segment?

A) 1 1

B) 1 2

C) 2 3

D) 3 2
```
**my answer:** `C` <br>
**correct answer:** `C`<br>
**Rationale:**
```
Basic code tracing; r was assigned from s which was assigned to 2 and s was assigned from t which was assigned to 3
```

## Question 11:
```
Directions: For the question or incomplete statement below, two of the suggested answers are correct.
For this question, you must select both correct choices to earn credit. No partial credit will be
earned if only one correct choice is selected. Select the two that are best in each case.

Which of the following are benefits of using well-named variables in a computer program?

Select two answers.

A) The program will run faster.

B) The program will be easier for people to read.

C) The program will have a greater data storage capacity.

D) The program will be easier to modify in the future.
```
**my answer:** `B / D` <br>
**correct answer:** `B / D`<br>
**Rationale:**
```
Variables. Do. Not. Increase. Performance.
Therefore, A and C are automatically wrong leaving B and D as the only viable options.
```

## Question 12:
```
The following algorithm indicates how the game is played. 
The game continues until the game is either won by landing on the red space or lost
when the piece moves off either end of the board.

Step 1:
    Place a game piece on a space that is not red and set a counter to 0.
Step 2:
    If the game piece is on a yellow space, move the game piece 3 positions to the left
    and go to step 3. Otherwise, if the game piece is on a black space, move the game
    piece 1 position to the left and go to step 3. Otherwise, if the game piece is on a
    green space, move the game piece 2 positions to the right and go to step 3.
Step 3:
    Increase the value of the counter by 1.
Step 4:
    If game piece is on the red space or moved off the end of the game board, the game is complete. Otherwise, go back to step 2.

If a game is begun by placing the game piece on the rightmost black space for step 1,
what will be the value of the counter at the end of the game?

A) 2
B) 3
C) 4
D) 5

```
**my answer:** `C` <br>
**correct answer:** `C`<br>
**Rationale:**
```
Starting on the rightmost black space, the game piece moves one space left to a yellow space,
raising the counter to 1. Next, it shifts three spaces left to another yellow space and updates
the counter to 2. From there, it moves three spaces left to a green space, bringing the counter
to 3. Finally, it travels two spaces right to the red space, setting the counter to 4 and ending the algorithm.

leaving C as the only viable option
```

## Question 13:
```
Assume that the string oldString contains at least 4 characters. A programmer is
writing a code segment that is intended to remove the first two characters and the
last two characters from oldString and assign the result to newString.

For example, if oldString contains "student", then newString should contain "ude".

Which of the following code segments can be used to assign the intended string to newString ?

Select two answers.

A) newString substring(oldString, 3, len(oldString) - 4)

B) newString substring(oldString, 3, len(oldString) - 2)

C) tempString substring(oldString, 3, len(oldString) - 2)

   newString substring(tempString, 1, len(tempString) - 2)

D)  tempString1 substring(oldString, 1, 2)

    tempString2 substring(oldString, len(oldString) - 2, 2)

    newString concat(tempString1, tempString2)
```
**my answer:** `A` <br>
**correct answer:** `A`<br>
**Rationale:**
```
To remove the first 2 characters of oldString, this code segment takes a substring
starting at position 3. To remove the last 2 characters of oldString, the substring
ends at the position that is 4 characters less than the length of oldString
(since 4 characters are removed).

Therefore, A is the only viable option
```
## Question 14:
```
Which of the following can be used to store the string "jackalope"
in the string variable animal ?

Select two answers.

A)

animal Substring ("antelope", 5, 4)

animal Concat (animal, "a")

animal Concat (Substring ("jackrabbit", 1, 4), animal)

B)

animal Substring ("antelope", 5, 4)

animal Concat ("a", animal)

animal Concat (Substring ("jackrabbit", 1, 4), animal)

C)

animal Substring ("jackrabbit", 1, 4)

animal Concat (animal, "a")

animal Concat (animal, Substring ("antelope", 5, 4))

D)

animal Substring ("jackrabbit", 1, 4)

animal Concat (animal, "a")

animal Concat (Substring ("antelope", 5, 4), animal)
```
**my answer:** `A / C` <br>
**correct answer:** `B / C `<br>
**Rationale:**
```
I am going to be blunt, I guessed this question; now I can see that A spelt "jacklopea",
B / C spelt "jackalope", and spelt "lopejacka"

I can improve at this specific skill by breaking down string operations step-by-step on paper;
write out what animal holds after each line of code is executed rather than relying on a guess.

Therefore, B/C are the only viable options
```


## Question 15:
```
To attend a particular camp, a student must be either at least 13 years old
or in grade 9 or higher, but must not yet be 18 years old. Let age represent
a student’s age and let grade represent the student’s grade level. Which of
the following expressions evaluates to true if the student is eligible to
attend the camp and evaluates to false otherwise?

A) ((age ≥ 13) OR (grade ≥ 9)) AND (age ≤ 18)

B) ((age ≥ 13) OR (grade ≥ 9)) AND (age < 18)

C) ((age ≥ 13) OR (grade ≥ 9)) OR (age ≤ 18)

D) ((age ≥ 13) OR (grade ≥ 9)) OR (age < 18)
```
**my answer:** `B` <br>
**correct answer:** `B`<br>
**Rationale:**
```
The correct response is looking if age is above (or is 13), OR grade is above
(or is 9th), AND if age is strictly less than 18.

The only response that correctly suffices these conditions is B, making it the only viable option.
```

## Question 16:
```
For which of the following input values will the circuit have an output of true ?

(A OR B) ]
            -----> AND --> output
(C AND D)]

A) A = true,  B = true,  C = true,  D = false

B) A = true,  B = false, C = false, D = true

C) A = false, B = true,  C = true,  D = true

D) A = false, B = false, C = true,  D = true
```
**my answer:** `C` <br>
**correct answer:** `C`<br>
**Rationale:**
```
C is the answer as it correctly applies booleans to the logic gate:
if A is false, but B is true, the OR gate would be true. if C and D are true, the 
AND gate would be true. Since True AND True outputs True, C is the only viable option
```

## Question 17:
```
Consider the following code segment.
The figure presents eight blocks of code that consist of 8 total lines.

Line 1: [begin block] a ← true [end block]
Line 2: [begin block] b ← false [end block]
Line 3: [begin block] c ← true [end block]
Line 4: [begin block] a ← [begin block] NOT [begin block] a OR b [end block] [end block] AND c [end block]
Line 5: [begin block] c ← c AND a [end block]
Line 6: [begin block] DISPLAY [begin block] a [end block] [end block]
Line 7: [begin block] DISPLAY [begin block] b [end block] [end block]
Line 8: [begin block] DISPLAY [begin block] c [end block] [end block]

What is displayed as a result of executing the code segment?

A) true true true

B) false false false

C) true false true

D) false false true
```
**my answer:** `B` <br>
**correct answer:** `B`<br>
**Rationale:**
```
following the code:
if a = T, b = F, and c = T, NOT(a OR b) = NOT(True) which would make a = F
True AND False would make c = F.

As a result, the output would be False, False, False, which makes B the answer.
```

## Question 18:
```
Which 3x5 grid (A, B, C, or D) causes the following robot navigation program
to fail to reach the gray goal square?

REPEAT UNTIL (GoalReached) {
    IF (CAN_MOVE(forward)) MOVE_FORWARD();
    ELSE IF (CAN_MOVE(right)) ROTATE_RIGHT();
    ELSE IF (CAN_MOVE(left)) ROTATE_RIGHT();
}

A:

    Row 1: white, white, gray

    Rows 2–4: white, black, black

    Row 5: white, white (robot)

B:

    Row 1: gray, white, white

    Row 2: black, black, white

    Row 3: white, white, white

    Row 4: white, black, black

    Row 5: white, white (robot)

C:

    Row 1: white, white, gray

    Row 2: black, white, black

    Row 3: white, white, black

    Row 4: white, black, black

    Row 5: white, white (robot)

D:

    Row 1: gray, white, white

    Row 2: black, white, black

    Row 3: white, white, black

    Row 4: white, black, black

    Row 5: white, white (robot)
```
**my answer:** `D` <br>
**correct answer:** `D`<br>
**Rationale:**
```
The robot ONLY has if statements. As a result, the code will periodically cycle.

This means that eventually when the robot reaches the final turn, it would turn to the
right since the order determined that the robot should turn right, leaving the robot trapped.

This leaves D as the only viable option.
```
## Question 19:
```
Assume that the Boolean variable x is assigned the value true and the Boolean variable y
is assigned the value false.
Which of the following will display the value true ?

A)

IF (x) {
    DISPLAY(x OR y)
}

B)

IF (x OR y) {
    DISPLAY(x)
}

C)

IF (x OR y) {
    DISPLAY(x AND y)
}

D)

IF (x AND y) {
    DISPLAY(x OR y)
}
```
**my answer:** `A / B` <br>
**correct answer:** `A / B`<br>
**Rationale:**
```
A is the answer since if True, the code block will run True OR False, which evaluates to True.
B is the answer since if True OR False, the code block will run True, which evaluates to True.

The others evaluate to False

Therefore, A / B are the only viable options
```

## Question 20:
```
In a certain video game, players are awarded bonus points at the end of a level based on the value of the integer variable timer. The bonus points are awarded as follows.

    If timer is less than 30, then 500 bonus points are awarded.
    If timer is between 30 and 60 inclusive, then 1000 bonus points are awarded.
    If timer is greater than 60, then 1500 bonus points are awarded.

Which of the following code segments assigns the correct number of bonus points to bonus for all possible values of timer ?

Select two answers.

A)

IF (timer < 30) {
    bonus ← 500
}
ELSE {
    IF (timer ≥ 30 AND timer ≤ 60) {
        bonus ← 1000
    }
    ELSE {
        bonus ← 1500
    }
}    DISPLAY(x OR y)
}

B)

IF (timer < 30) {
    bonus ← 500
}
IF (timer ≥ 30 AND timer ≤ 60) {
    bonus ← 1000
}
IF (timer > 60) {
    bonus ← 1500
}    DISPLAY(x)
}

C)

bonus ← 500
IF (timer ≥ 30) {
    bonus ← bonus + 500
}
IF (timer > 60) {
    bonus ← bonus + 500
}

D)

IF (timer < 30) {
    bonus ← 500
}
IF (timer ≥ 30 AND timer ≤ 60) {
    bonus ← 1000
}
IF (timer > 60) {
    bonus ← 1500
}
```
**my answer:** `A / C` <br>
**correct answer:** `A / D`<br>
**Rationale:**
```
Although I got A correct, C is not correct because using separate, independent IF blocks allows values to overwrite each other. For example, if timer is greater than 60, bonus is initially set to 1500 in the first block, but then incorrectly overwritten to 1000 in the second block.

However, D is correct because its conditions properly handle each range (timer > 60, between 30 and 60, and less than 30) without conflicting or overwriting, successfully assigning the correct bonus points for every possible timer value.

I can improve at this skill when dealing with ranges to overlap or build upon each other, trace edge cases (like a high timer value) through every single block to see if later conditions inadvertently overwrite earlier assignments.

Therefore, A / D are the only viable options
```

## Question 21:
```
Consider the code segment below:

IF (onTime) {
    DISPLAY("Hello.")
}
ELSE {
    IF (absent) {
        DISPLAY("Is anyone there?")
    }
    ELSE {
        DISPLAY("Better late than never.")
    }
}

If the variables onTime and absent both have the value false, what is displayed as a result of running the code segment?

A) Is anyone there?

B) Better late than never.

C) Hello. Is anyone there?

D) Hello. Better late than never.
```
**my answer:** `B` <br>
**correct answer:** `B`<br>
**Rationale:**
```
B is correct since onTime is False, the else block will run and since absent is False,
the else block of the else block will run, displaying "Better Late than never."

Therefore, B is the only viable option
```

## Question 22:

```
Ticket prices for a science museum are shown in the following table.

Type of Ticket              | General Admission Cost (in dollars) | Guided Tour Cost (in dollars)
----------------------------|-------------------------------------|------------------------------
Regular (ages 13 and up)    | 8                                   | 10
Child (ages 12 and below)   | 6                                   | 8

A programmer is creating an algorithm to display the cost of a ticket based on the information in the table. The programmer uses the integer variable age for the age of the ticket recipient. The Boolean variable includesTour is true when the ticket is for a guided tour and is false when the ticket is for general admission.

Which of the following code segments correctly displays the cost of a ticket?

A)

cost ← 6
IF ((age > 12) OR includesTour)
{
    cost ← cost + 2
}
DISPLAY (cost)

B)

cost ← 6
IF (age > 12)
{
    cost ← cost + 2
}
IF (includesTour)
{
    cost ← cost + 2
}
DISPLAY (cost)

C)

cost ← 6
IF (age > 12)
{
    IF (includesTour)
    {
        cost ← cost + 2
    }
}
DISPLAY (cost)

D)

cost ← 6
IF (age > 12)
{
    cost ← cost + 2
}
ELSE
{
    IF (includesTour)
    {
        cost ← cost + 2
    }
}
DISPLAY (cost)
```

**my answer:** `B` <br>
**correct answer:** `B`<br>
**Rationale:**
```
For choice B, the code segment initially sets cost to 6 (the cheapest possible ticket price), 
then increases cost by 2 for people whose age is greater than 12. Regardless of the person’s age, 
cost is increased by 2 for people going on a guided

Therefore, B is the only viable option
```

## Question 23:

```
A robot (represented as a triangle) starts in the center square (row 3, column 3) of a 5x5 grid, facing toward the top.

The following code segment is used to move the robot in the grid:

count ← 1
REPEAT 4 TIMES
{
    REPEAT count TIMES
    {
        MOVE_FORWARD()
    }
    ROTATE_LEFT()
    count ← count + 1
}

Which of the following code segments will move the robot from the center square along the same path as the code segment above?

A)

count ← 0
REPEAT 4 TIMES
{
    count ← count + 1
    REPEAT count TIMES
    {
        MOVE_FORWARD()
    }
    ROTATE_LEFT()
}

B)

count ← 0
REPEAT 4 TIMES
{
    count ← count + 1
    ROTATE_LEFT()
    REPEAT count TIMES
    {
        MOVE_FORWARD()
    }
}

C)

count ← 0
REPEAT 4 TIMES
{
    REPEAT count TIMES
    {
        ROTATE_LEFT()
    }
    MOVE_FORWARD()
    count ← count + 1
}

D)

count ← 0
REPEAT 4 TIMES
{
    ROTATE_LEFT()
    REPEAT count TIMES
    {
        MOVE_FORWARD()
    }
    count ← count + 1
}

```

**my answer:** `B` <br>
**correct answer:** `A`<br>
**Rationale:**
```
In full honestly, I guessed for this question since I was confused about the robotics featured in this question.
But in retrospect, the only difference in Option A is that count is initialized to 0 instead of 1,
and the increment step (count ← count + 1) takes place at the beginning of the outer loop rather than at the end.

In B, the code segment causes the robot to rotate left before moving forward, causing the robot to follow a
different path. The robot ends in the upper-right corner of the grid, facing toward the top of the grid.

In C, the robot ends in the center square of the grid, facing toward the bottom of the grid.

and finally in D, the robot rotates left, but does not move forward; instead, robot ends in the upper-right
corner of the grid, facing toward the top of the grid.

I can improve at this skill by manually trace the first iteration of the loop. Tracking even just the first few
movements will likely show whether a code segment turns before or after moving.

Therefore, making A a viable option to solve the problem in this code.
```

## Question 24:

```
Consider the following program code.

i ← 0
sum ← 0
REPEAT UNTIL (i = 4)
{
    i ← 1
    sum ← sum + i
    i ← i + 1
}
DISPLAY (sum)

Which of the following best describes the result of running the program code?

A) The number 0 is displayed.

B) The number 6 is displayed.

C) The number 10 is displayed.

D) Nothing is displayed; the program results in an infinite loop.
```
**my answer:** `D` <br>
**correct answer:** `D`<br>
**Rationale:**
```
the code just runs the while loop infinitely since it constantly sets i = 1 per iteration of i, unable to break free from it.

Therefore, A, B, and C are NOT valid responses; which leaves D as the answer.
```

## Question 25:

```
Consider the following code segment. Assume that index1 is a number between 1 and LENGTH(theList),
inclusive, and index2 is a number between 2 and LENGTH(theList) - 1, inclusive.

    theList [9, -1, 5, 2, 4, 8]

    x theList[index1] + theList[index2]

What is the largest possible value that the variable x can have after the code segment executes?

A) 17

B) 14

C) 11

D) 4
```
**my answer:** `A` <br>
**correct answer:** `B`<br>
**Rationale:**
```
I do not know what happened; it is abundantly clear that the answer is B since index1 is a number between 1-6
while index2 is a number between 2-5

so 9 (the largest number index 1 can be) + 5 (the largest number index2 can be) = 14; which leaves B as the answer.

Resulting B as the only viable option here.

indeed, reading is a prerequisite of AP CSP
```


