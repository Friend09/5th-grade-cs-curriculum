# Module 3: Introduction to Python Programming
## Weeks 13-24 | From Scratch to Python - Your Text-Based Coding Journey!

### 🐍 Welcome to Python Programming!

Congratulations on completing Scratch! Now you're ready to learn Python - a real programming language used by professional programmers, scientists, and even at companies like Google, Netflix, and NASA!

### 📚 What You'll Learn

By the end of this module, you'll be able to:
- [ ] Write programs using Python code (not blocks!)
- [ ] Create fun games and useful tools
- [ ] Understand how professional programmers write code
- [ ] Debug your own programs when things go wrong
- [ ] Build 12 exciting Python projects

### 🛠️ Setup (Do This First!)

**Step 1: Check if Python is Installed**
1. Open Terminal (Applications → Utilities → Terminal)
2. Type: `python3 --version`
3. You should see something like "Python 3.x.x"
4. If not, ask your parent to help install Python from python.org

**Step 2: Set Up VS Code**
1. Open VS Code
2. Create a new folder: "PythonProjects"
3. Open this folder in VS Code (File → Open Folder)
4. Install Python extension (click Extensions icon, search "Python", install)

**Step 3: Test Your Setup**
1. Create a new file: `hello.py`
2. Type: `print("Hello, Python!")`
3. Click Run button (▶️ at top right)
4. You should see "Hello, Python!" in the output

✅ If you see the message, you're ready to start!

---

## WEEK 13: Python Basics - Your First Programs

### Day 1: Print Statements & Comments

**Today's Goal**: Learn to display messages and write notes in your code

**New Concepts**:
- `print()` function - shows messages on screen
- Comments - notes for humans (computer ignores them)

**Step-by-Step Activity**:

1. Create new file: `day1_hello.py`

2. Type this code:

```python
# My First Python Program
# Created by: [Your Name]
# Date: [Today's Date]

print("Hello, I am learning Python!")
print("This is going to be awesome!")

# This is a comment - Python ignores this line
print("Python is fun!")  # You can also add comments at the end of lines
```

3. Run it! Click the ▶️ button

**Practice Challenges**:
- [ ] Print your name, age, and favorite hobby
- [ ] Add 5 comments explaining what each print statement does
- [ ] Make Python tell a short joke (setup line, punchline)

**Example Challenge Solution**:

```python
# About Me Program
print("My name is Bhagat")
print("I am 10 years old")  # My age
print("I love coding!")  # My favorite hobby

# Here's a joke!
print("Why did the programmer quit his job?")
print("Because he didn't get arrays!") # Get a raise!
```

---

### Day 2: Variables - Storing Information

**Today's Goal**: Learn to save and reuse information in your programs

**New Concepts**:
- Variables - boxes that hold information
- Variable names - how we label our boxes
- Different types of data: text (strings), numbers (integers), decimals (floats)

**Step-by-Step Activity**:

1. Create new file: `day2_variables.py`

2. Type this code:

```python
# Variables are like labeled boxes that store information

# Storing text (strings use quotes)
name = "Bhagat"
favorite_game = "Minecraft"

# Storing numbers (no quotes needed)
age = 10
score = 9500

# Storing decimals
height = 4.5

# Using variables in print statements
print("My name is", name)
print("I am", age, "years old")
print("My favorite game is", favorite_game)
print("My high score is", score)
print("I am", height, "feet tall")
```

3. Run it and see your information displayed!

**Understanding Variables**:
Think of variables like labeled boxes:
- `name = "Bhagat"` → Put "Bhagat" in a box labeled "name"
- `age = 10` → Put number 10 in a box labeled "age"
- When you use the variable name, Python looks in that box

**Practice Challenges**:
- [ ] Create variables for your favorite color, food, and movie
- [ ] Store your birth year and calculate how old you'll be in 2030
- [ ] Create a variable for your school name and print it 3 times

**Example Challenge**:

```python
# My Favorites
favorite_color = "blue"
favorite_food = "pizza"
favorite_movie = "Spider-Man"

print("My favorite color is", favorite_color)
print("My favorite food is", favorite_food)
print("I love watching", favorite_movie)

# Age calculator
birth_year = 2014
future_year = 2030
age_in_future = future_year - birth_year
print("In 2030, I will be", age_in_future, "years old!")
```

---

### Day 3: Getting Input from Users

**Today's Goal**: Make your programs interactive by asking questions

**New Concepts**:
- `input()` function - asks user for information
- Storing user input in variables

**Step-by-Step Activity**:

1. Create new file: `day3_input.py`

2. Type this code:

```python
# Interactive Personal Information Program

print("Welcome to the About Me Program!")
print("-" * 40)  # This prints 40 dashes

# Ask user for information
name = input("What is your name? ")
age = input("How old are you? ")
favorite_subject = input("What's your favorite school subject? ")
hobby = input("What do you like to do for fun? ")

# Display the information
print("\n" + "=" * 40)  # \n makes a new line
print("Here's what I learned about you:")
print("=" * 40)
print("Name:", name)
print("Age:", age)
print("Favorite Subject:", favorite_subject)
print("Hobby:", hobby)
print("\nThanks for sharing,", name + "!")
```

3. Run it and answer the questions!

**Practice Challenges**:
- [ ] Create a "Dream Vacation" program that asks where, when, and who with
- [ ] Make a "Favorite Things" survey with 5 questions
- [ ] Create a program that asks for two numbers and shows them together

**Example Challenge**:

```python
# Dream Vacation Planner
print("🏝️  DREAM VACATION PLANNER  🏝️")
print()

destination = input("Where would you like to go? ")
travel_buddy = input("Who would you bring with you? ")
activity = input("What would you do there? ")

print("\n" + "✈️ " * 15)
print("YOUR DREAM VACATION:")
print("Destination:", destination)
print("Travel Companion:", travel_buddy)
print("Main Activity:", activity)
print("✈️ " * 15)
print("\nSounds like an amazing trip!")
```

---

### Day 4: Math Operations

**Today's Goal**: Use Python as a super calculator!

**New Concepts**:
- Addition (`+`), Subtraction (`-`), Multiplication (`*`), Division (`/`)
- Integer division (`//`), Remainder (`%`), Power (`**`)

**Step-by-Step Activity**:

1. Create new file: `day4_math.py`

2. Type this code:

```python
# Python Math Operations

# Basic math
print("ADDITION:")
print("5 + 3 =", 5 + 3)

print("\nSUBTRACTION:")
print("10 - 4 =", 10 - 4)

print("\nMULTIPLICATION:")
print("6 * 7 =", 6 * 7)

print("\nDIVISION:")
print("20 / 4 =", 20 / 4)

# Special operations
print("\nSPECIAL OPERATIONS:")
print("10 ** 2 =", 10 ** 2, "(10 to the power of 2)")
print("17 % 5 =", 17 % 5, "(remainder when 17 is divided by 5)")

# Using variables in math
print("\nMATH WITH VARIABLES:")
x = 15
y = 4
print("x =", x)
print("y =", y)
print("x + y =", x + y)
print("x * y =", x * y)
```

3. Run it and see Python do math!

**Practice Challenges**:
- [ ] Create a program that asks for two numbers and shows all math operations
- [ ] Calculate how many days old you are (age × 365)
- [ ] Make a tip calculator (ask for bill amount, calculate 15% tip)

**Tip Calculator Example**:

```python
# Tip Calculator
print("💵 TIP CALCULATOR 💵")
print()

bill = float(input("Enter the bill amount: $"))
tip_percent = 15
tip_amount = bill * (tip_percent / 100)
total = bill + tip_amount

print("\nBill: $", bill)
print("Tip (15%): $", round(tip_amount, 2))
print("Total: $", round(total, 2))
```

---

### Day 5: Week 13 Project - Personal Info Program

**Today's Goal**: Combine everything you learned this week!

**Project Requirements**:
- [ ] Ask user for their name, age, and birthday
- [ ] Ask for their two favorite numbers
- [ ] Calculate and display:
  - How old they'll be in 10 years
  - The sum of their two favorite numbers
  - The product of their two favorite numbers
- [ ] Display everything in a nice formatted report

**Project Template**:

```python
# Week 13 Project: All About Me
# Your Name: _________________
# Date: _________________

print("=" * 50)
print("     WELCOME TO THE ALL ABOUT ME PROGRAM")
print("=" * 50)
print()

# Get user information
name = input("What is your name? ")
age = int(input("How old are you? "))  # int() converts to a number
birthday = input("When is your birthday? (month/day) ")

# Get favorite numbers
num1 = int(input("Enter your first favorite number: "))
num2 = int(input("Enter your second favorite number: "))

# Calculations
age_in_10_years = age + 10
sum_of_numbers = num1 + num2
product_of_numbers = num1 * num2

# Display results
print("\n" + "🌟 " * 20)
print("         YOUR PERSONAL REPORT")
print("🌟 " * 20)
print()
print("Name:", name)
print("Current Age:", age)
print("Birthday:", birthday)
print()
print("In 10 years, you will be", age_in_10_years, "years old!")
print()
print("Your favorite numbers are", num1, "and", num2)
print("When you add them:", num1, "+", num2, "=", sum_of_numbers)
print("When you multiply them:", num1, "×", num2, "=", product_of_numbers)
print()
print("Thank you for using the program,", name + "! 🎉")
```

**Extension Ideas**:
- Add more favorite things (color, food, etc.)
- Calculate how many days until their next birthday
- Add ASCII art decorations
- Calculate more math with their numbers (division, powers, etc.)

---

## WEEK 14: Conditionals - Making Decisions

### Day 6: If Statements

**Today's Goal**: Make your program make choices!

**New Concepts**:
- `if` statements - do something only if condition is true
- Comparison operators: `==` (equal), `>` (greater), `<` (less)

**Step-by-Step Activity**:

1. Create new file: `day6_if_statements.py`

2. Type this code:

```python
# If Statements - Making Decisions

# Simple if statement
age = int(input("How old are you? "))

if age >= 10:
    print("You're old enough to learn Python!")

if age < 10:
    print("You're young, but you can still learn!")

# Using == (equal to)
favorite_color = input("What's your favorite color? ")

if favorite_color == "blue":
    print("Blue is my favorite color too!")

# Number comparison
score = int(input("What score did you get? "))

if score >= 90:
    print("Amazing job! That's an A!")

if score >= 80:
    print("Great work! That's a B!")
```

**Important**:
- Use `==` to check if two things are equal (not `=`)
- `=` is for storing values in variables
- `==` is for comparing values
- Indentation matters! Code after `if` must be indented (4 spaces)

**Practice Challenges**:
- [ ] Ask for password and check if it's correct
- [ ] Check if a number is greater than 100
- [ ] Make a program that checks if someone typed your name

---

### Day 7: If-Else Statements

**Today's Goal**: Give your program two choices

**New Concepts**:
- `else` - what to do if the condition is false

**Step-by-Step Activity**:

1. Create new file: `day7_if_else.py`

2. Type this code:

```python
# If-Else Statements

# Age checker
age = int(input("How old are you? "))

if age >= 13:
    print("You're a teenager!")
else:
    print("You're not a teenager yet!")

# Even or odd checker
number = int(input("Enter a number: "))

if number % 2 == 0:
    print(number, "is EVEN")
else:
    print(number, "is ODD")

# Temperature checker
temp = int(input("What's the temperature? "))

if temp >= 70:
    print("It's warm! Go outside!")
else:
    print("It's cold! Stay warm!")
```

**Practice Challenges**:
- [ ] Create a "Favorite Game" checker (if they say your favorite game, reply excitedly)
- [ ] Make a "Big Number" detector (checks if number is greater than 1000)
- [ ] Build a simple password login (correct = success, wrong = try again message)

---

### Day 8: Elif Statements

**Today's Goal**: Make programs with multiple choices!

**New Concepts**:
- `elif` (else if) - check multiple conditions
- Combining multiple conditions

**Step-by-Step Activity**:

1. Create new file: `day8_elif.py`

2. Type this code:

```python
# Elif Statements - Multiple Choices

# Grade calculator
score = int(input("Enter your test score: "))

if score >= 90:
    print("Grade: A - Excellent!")
elif score >= 80:
    print("Grade: B - Great job!")
elif score >= 70:
    print("Grade: C - Good work!")
elif score >= 60:
    print("Grade: D - Keep practicing!")
else:
    print("Grade: F - Let's study together!")

# Age group identifier
age = int(input("How old are you? "))

if age < 5:
    print("You're a preschooler!")
elif age < 10:
    print("You're in elementary school!")
elif age < 13:
    print("You're almost a teenager!")
elif age < 18:
    print("You're a teenager!")
else:
    print("You're an adult!")
```

**Practice Challenges**:
- [ ] Create a "Size Classifier" (small < 10, medium 10-99, large >= 100)
- [ ] Make a "Weather Adviser" (different advice for different temperatures)
- [ ] Build a "Favorite Number Guesser" with hints (too low, too high, correct)

---

### Day 9: Logical Operators (and, or, not)

**Today's Goal**: Check multiple conditions at once

**New Concepts**:
- `and` - both conditions must be true
- `or` - at least one condition must be true
- `not` - opposite/reverse the condition

**Step-by-Step Activity**:

1. Create new file: `day9_logic.py`

2. Type this code:

```python
# Logical Operators

# Using AND - both must be true
age = int(input("How old are you? "))
has_permission = input("Do you have permission? (yes/no) ")

if age >= 10 and has_permission == "yes":
    print("You can play the game!")
else:
    print("Sorry, you need to be 10+ AND have permission.")

# Using OR - at least one must be true
day = input("What day is it? ")

if day == "Saturday" or day == "Sunday":
    print("It's the weekend! No school!")
else:
    print("It's a weekday. Time for school!")

# Using NOT - opposite
is_raining = input("Is it raining? (yes/no) ")

if not is_raining == "yes":
    print("Great! You can play outside!")
else:
    print("Stay inside and code!")
```

**Practice Challenges**:
- [ ] Create an amusement park ride checker (must be tall enough AND have ticket)
- [ ] Make a "Free Time Checker" (weekend OR school vacation)
- [ ] Build a movie rating checker (check age appropriate with 'and')

---

### Day 10: Week 14 Project - Number Guessing Game

**Today's Goal**: Build your first real game!

**Project Code**:

```python
# Number Guessing Game
import random

print("🎯 NUMBER GUESSING GAME 🎯")
print("I'm thinking of a number between 1 and 20!")
print()

# Computer picks random number
secret_number = random.randint(1, 20)
attempts = 0
max_attempts = 5

# Game loop
while attempts < max_attempts:
    attempts = attempts + 1
    print("Attempt", attempts, "of", max_attempts)

    guess = int(input("Enter your guess: "))

    if guess == secret_number:
        print("🎉 YOU WON! You guessed it in", attempts, "tries!")
        break
    elif guess < secret_number:
        print("📈 Too low! Try a higher number.")
    else:
        print("📉 Too high! Try a lower number.")

    remaining = max_attempts - attempts
    if remaining > 0:
        print("You have", remaining, "attempts left.")
        print()

# If player didn't win
if guess != secret_number:
    print("😔 Game Over! The number was", secret_number)
    print("Better luck next time!")
```

**Extension Ideas**:
- Change the number range (1-50 or 1-100)
- Add different difficulty levels
- Give "hot" or "cold" hints
- Add a play again feature

---

## WEEK 15-16: Loops - Repeating Actions

### Day 11: While Loops

**Today's Goal**: Make code repeat until a condition is met

**New Concepts**:
- `while` loops - repeat while condition is true
- Loop control - making loops stop

**Step-by-Step Activity**:

1. Create new file: `day11_while_loops.py`

2. Type this code:

```python
# While Loops - Repeating Actions

# Simple countdown
print("Countdown:")
count = 5
while count > 0:
    print(count)
    count = count - 1
print("Blast off! 🚀")

# Keep asking until correct
print("\nGuess my favorite number (1-10):")
favorite = 7
guess = 0

while guess != favorite:
    guess = int(input("Enter guess: "))
    if guess != favorite:
        print("Nope! Try again.")
    else:
        print("Correct! 🎉")

# Running total
print("\nEnter numbers to add (enter 0 to stop):")
total = 0
number = -1  # Start with non-zero

while number != 0:
    number = int(input("Enter a number: "))
    total = total + number

print("The total is:", total)
```

**⚠️ Warning**: Be careful with while loops! Make sure they can end, or they'll run forever!

**Practice Challenges**:
- [ ] Make a countdown from any number to zero
- [ ] Create a "Keep guessing" game
- [ ] Build a running average calculator

---

### Day 12: For Loops

**Today's Goal**: Repeat code a specific number of times

**New Concepts**:
- `for` loops - repeat for each item
- `range()` - create sequence of numbers

**Step-by-Step Activity**:

1. Create new file: `day12_for_loops.py`

2. Type this code:

```python
# For Loops - Counting and Repeating

# Count from 1 to 10
print("Counting to 10:")
for number in range(1, 11):  # Goes from 1 to 10
    print(number)

# Print something 5 times
for i in range(5):
    print("Python is fun!")

# Multiplication table
number = int(input("\nWhat number multiplication table? "))
for i in range(1, 11):
    result = number * i
    print(number, "×", i, "=", result)

# Loop through names
print("\nSaying hello:")
names = ["Alice", "Bob", "Charlie", "Diana"]
for name in names:
    print("Hello,", name + "!")
```

**Understanding range()**:
- `range(5)` → 0, 1, 2, 3, 4 (stops before 5)
- `range(1, 6)` → 1, 2, 3, 4, 5 (stops before 6)
- `range(2, 10, 2)` → 2, 4, 6, 8 (steps by 2)

**Practice Challenges**:
- [ ] Print your name 20 times
- [ ] Create a times table for any number
- [ ] Make a countdown using for loop

---

### Day 13-14: Loop Projects

**Project 1: Pattern Maker**

```python
# Pattern Maker

# Triangle pattern
print("TRIANGLE PATTERN:")
for i in range(1, 6):
    print("*" * i)

# Reverse triangle
print("\nREVERSE TRIANGLE:")
for i in range(5, 0, -1):
    print("*" * i)

# Number pyramid
print("\nNUMBER PYRAMID:")
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()  # New line after each row
```

**Project 2: Times Table Generator**

```python
# Times Table Generator

number = int(input("Which times table? "))
end = int(input("Up to what number? "))

print("\n" + "=" * 30)
print(f"Times Table for {number}")
print("=" * 30)

for i in range(1, end + 1):
    result = number * i
    print(f"{number} × {i} = {result}")
```

---

## WEEK 17-18: Lists and Strings

### Day 15: Introduction to Lists

**Today's Goal**: Store multiple items in one variable

**New Concepts**:
- Lists - collections of items
- Accessing list items
- Adding and removing items

**Step-by-Step Activity**:

1. Create new file: `day15_lists.py`

2. Type this code:

```python
# Lists - Collections of Items

# Creating lists
favorite_games = ["Minecraft", "Roblox", "Fortnite"]
lucky_numbers = [7, 13, 21, 42]
mixed_list = ["Python", 100, 3.14, True]

# Accessing items (starts at 0!)
print("First game:", favorite_games[0])
print("Second game:", favorite_games[1])
print("Last game:", favorite_games[2])

# Adding items
favorite_games.append("Among Us")
print("Updated list:", favorite_games)

# Removing items
favorite_games.remove("Fortnite")
print("After removing:", favorite_games)

# List length
print("Number of games:", len(favorite_games))

# Looping through lists
print("\nAll my favorite games:")
for game in favorite_games:
    print("- " + game)
```

**Practice Challenges**:
- [ ] Create a list of your favorite foods
- [ ] Make a to-do list and remove items as "completed"
- [ ] Build a shopping list program

---

### Day 16: String Operations

**Today's Goal**: Master text manipulation

**New Concepts**:
- String methods
- String slicing
- String formatting

**Step-by-Step Activity**:

1. Create new file: `day16_strings.py`

2. Type this code:

```python
# String Operations

name = "Python Programming"

# String methods
print("Original:", name)
print("Uppercase:", name.upper())
print("Lowercase:", name.lower())
print("Length:", len(name))

# Checking contents
text = "I love coding"
if "love" in text:
    print("Found the word 'love'!")

# String slicing
word = "Python"
print("First letter:", word[0])
print("First 3 letters:", word[0:3])
print("Last 3 letters:", word[-3:])

# Splitting strings
sentence = "Hello Python World"
words = sentence.split()
print("Words:", words)

# Joining strings
words = ["I", "love", "Python"]
sentence = " ".join(words)
print("Joined:", sentence)
```

**Practice Challenges**:
- [ ] Create a program that counts vowels in a word
- [ ] Make a "Name Formatter" that capitalizes names
- [ ] Build a word reverser

---

## WEEK 19-20: Functions

### Day 17: Creating Functions

**Today's Goal**: Write reusable code blocks

**New Concepts**:
- Defining functions
- Calling functions
- Function parameters

**Step-by-Step Activity**:

1. Create new file: `day17_functions.py`

2. Type this code:

```python
# Functions - Reusable Code

# Simple function
def say_hello():
    print("Hello!")
    print("Welcome to Python!")

# Call the function
say_hello()

# Function with parameters
def greet_person(name):
    print("Hello, " + name + "!")
    print("Nice to meet you!")

greet_person("Bhagat")
greet_person("Python Learner")

# Function with multiple parameters
def add_numbers(num1, num2):
    total = num1 + num2
    print(num1, "+", num2, "=", total)

add_numbers(5, 3)
add_numbers(100, 250)

# Function that returns a value
def multiply(a, b):
    result = a * b
    return result

answer = multiply(6, 7)
print("6 × 7 =", answer)
```

**Practice Challenges**:
- [ ] Create a function that prints your favorite joke
- [ ] Make a calculator function for each operation (+, -, ×, ÷)
- [ ] Build a function that calculates area of rectangle

---

### Day 18-20: Advanced Functions & Final Projects

**Project: Calculator Program**

```python
# Super Calculator

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Cannot divide by zero!"

def display_menu():
    print("\n" + "=" * 30)
    print("     SUPER CALCULATOR")
    print("=" * 30)
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Quit")
    print("=" * 30)

# Main program
while True:
    display_menu()
    choice = input("Choose operation (1-5): ")

    if choice == "5":
        print("Thanks for using the calculator!")
        break

    if choice in ["1", "2", "3", "4"]:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            result = add(num1, num2)
            print(f"\nResult: {num1} + {num2} = {result}")
        elif choice == "2":
            result = subtract(num1, num2)
            print(f"\nResult: {num1} - {num2} = {result}")
        elif choice == "3":
            result = multiply(num1, num2)
            print(f"\nResult: {num1} × {num2} = {result}")
        elif choice == "4":
            result = divide(num1, num2)
            print(f"\nResult: {num1} ÷ {num2} = {result}")
    else:
        print("Invalid choice! Please try again.")
```

---

## WEEK 21-22: Fun Projects

### Project Ideas:

**1. Rock Paper Scissors**
```python
import random

choices = ["rock", "paper", "scissors"]

player = input("Choose (rock/paper/scissors): ").lower()
computer = random.choice(choices)

print(f"\nYou chose: {player}")
print(f"Computer chose: {computer}")

if player == computer:
    print("It's a tie!")
elif (player == "rock" and computer == "scissors") or \
     (player == "paper" and computer == "rock") or \
     (player == "scissors" and computer == "paper"):
    print("You win! 🎉")
else:
    print("Computer wins!")
```

**2. Mad Libs Generator**
**3. Password Generator**
**4. Quiz Game**
**5. To-Do List Manager**

---

## WEEK 23-24: Final Python Projects

### Major Project Options:

1. **Text Adventure Game** - Create your own story-based game
2. **Simple Drawing Program** - Use turtle graphics
3. **Data Analyzer** - Read and analyze information
4. **Custom Game** - Design your own game!

### Example: Mini Text Adventure

```python
# Text Adventure Game

def start_game():
    print("🏰 CASTLE ADVENTURE 🏰")
    print("\nYou stand before a mysterious castle.")
    print("Do you:")
    print("1. Enter through the front door")
    print("2. Sneak around to the back")
    print("3. Climb the castle wall")

    choice = input("\nYour choice (1-3): ")

    if choice == "1":
        front_door()
    elif choice == "2":
        back_entrance()
    elif choice == "3":
        climb_wall()
    else:
        print("Invalid choice!")
        start_game()

def front_door():
    print("\nYou enter through the front door...")
    print("A friendly dragon greets you!")
    print("🐉 'Welcome, brave adventurer!'")
    print("\nYou WIN! The dragon gives you treasure! 🏆")

def back_entrance():
    print("\nYou sneak to the back...")
    print("You find a secret garden with magic flowers! 🌸")
    print("You WIN! You discover the garden's secret! ✨")

def climb_wall():
    print("\nYou start climbing...")
    print("Oops! You slip and fall into soft bushes. 🌿")
    print("Try again!")
    start_game()

# Start the game
start_game()
```

---

## 🎯 Module 3 Completion Checklist

### Skills Mastered:
- [ ] Write and run Python programs
- [ ] Use variables and data types
- [ ] Get input from users
- [ ] Make decisions with if/elif/else
- [ ] Repeat actions with while and for loops
- [ ] Work with lists and strings
- [ ] Create and use functions
- [ ] Build complete programs and games

### Projects Completed:
- [ ] Week 13: Personal Info Program
- [ ] Week 14: Number Guessing Game
- [ ] Week 15-16: Pattern Maker & Times Tables
- [ ] Week 17-18: Shopping List Manager
- [ ] Week 19-20: Calculator Program
- [ ] Week 21-22: Rock Paper Scissors / Mad Libs
- [ ] Week 23-24: Final Project (Text Adventure or Custom Game)

---

## 🚀 Tips for Success

1. **Type Every Example**: Don't copy-paste! Typing helps you learn
2. **Experiment**: Change numbers, text, and see what happens
3. **Make Mistakes**: Errors are how we learn!
4. **Save Your Work**: Save files with good names
5. **Add Comments**: Explain what your code does
6. **Test Often**: Run your code after every few lines
7. **Have Fun**: Add your own ideas to every project!

---

## 🐛 Common Errors and How to Fix Them

**SyntaxError: invalid syntax**
- Check for missing colons (:) after if, while, for, def
- Check for unclosed quotes or parentheses

**IndentationError**
- Make sure code after if/while/for/def is indented (4 spaces)
- Be consistent with tabs vs spaces

**NameError: name 'x' is not defined**
- Check spelling of variable names
- Make sure you created the variable before using it

**TypeError**
- Make sure you're using the right data type
- Use int() to convert to number, str() to convert to text

---

## 🎉 Congratulations!

You've completed Module 3! You can now:
- Write real Python programs
- Create interactive games
- Use professional programming concepts
- Build projects to share with others

**Next up: Module 4 - Web Development!** 🌐
You'll learn to create websites and put your Python skills online!

---

*Remember: Every expert was once a beginner. Keep coding, keep learning, and most importantly, keep having fun!* 🐍✨
