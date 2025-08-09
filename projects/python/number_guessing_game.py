#!/usr/bin/env python3
"""
Number Guessing Game - 5th Grade Python Project
A fun game where the computer thinks of a number and you try to guess it!

Learning Objectives:
- Practice using input() and print() functions
- Learn about random number generation
- Use while loops for repetition
- Apply if/elif/else conditional statements
- Handle user input validation
- Create engaging user experiences

Instructions for Students:
1. Read through the code and comments
2. Run the program to see how it works
3. Try to understand each section
4. Modify the code to add your own features!

Extension Ideas:
- Add difficulty levels (different number ranges)
- Keep track of high scores
- Add a play again feature
- Include hints based on how close the guess is
- Add a maximum number of attempts
"""

import random

def display_welcome():
    """Display a fun welcome message to the player"""
    print("🎯" * 20)
    print("   WELCOME TO THE NUMBER GUESSING GAME!")
    print("🎯" * 20)
    print()
    print("I'm thinking of a number between 1 and 100.")
    print("Can you guess what it is?")
    print("I'll give you hints to help you out!")
    print()

def get_player_name():
    """Get the player's name for a personalized experience"""
    name = input("What's your name, number detective? ")
    print(f"\nHi {name}! Let's see how good you are at guessing! 🕵️")
    return name

def generate_secret_number():
    """Generate a random number between 1 and 100"""
    return random.randint(1, 100)

def get_valid_guess():
    """Get a valid number guess from the player"""
    while True:
        try:
            guess = int(input("Enter your guess (1-100): "))
            if 1 <= guess <= 100:
                return guess
            else:
                print("Please enter a number between 1 and 100!")
        except ValueError:
            print("That's not a valid number! Please try again.")

def give_hint(guess, secret_number):
    """Give the player a helpful hint based on their guess"""
    difference = abs(guess - secret_number)
    
    if guess < secret_number:
        if difference <= 5:
            print("📈 Very close! Go a little higher!")
        elif difference <= 15:
            print("📈 Close! Go higher!")
        else:
            print("📈 Too low! Go much higher!")
    else:  # guess > secret_number
        if difference <= 5:
            print("📉 Very close! Go a little lower!")
        elif difference <= 15:
            print("📉 Close! Go lower!")
        else:
            print("📉 Too high! Go much lower!")

def play_game():
    """Main game function that runs one complete game"""
    display_welcome()
    player_name = get_player_name()
    secret_number = generate_secret_number()
    
    attempts = 0
    max_attempts = 10
    
    print(f"\nOkay {player_name}, I've picked my number!")
    print(f"You have {max_attempts} attempts. Good luck! 🍀")
    print("-" * 40)
    
    while attempts < max_attempts:
        attempts += 1
        print(f"\nAttempt {attempts}/{max_attempts}")
        
        guess = get_valid_guess()
        
        if guess == secret_number:
            print(f"\n🎉 CONGRATULATIONS {player_name.upper()}! 🎉")
            print(f"You guessed it! The number was {secret_number}")
            print(f"It took you {attempts} attempts!")
            
            # Give performance feedback
            if attempts <= 3:
                print("🏆 Amazing! You're a number guessing champion!")
            elif attempts <= 6:
                print("⭐ Great job! You're really good at this!")
            else:
                print("👍 Nice work! You stuck with it and won!")
            
            return True  # Player won
        
        else:
            give_hint(guess, secret_number)
            remaining = max_attempts - attempts
            if remaining > 0:
                print(f"You have {remaining} attempts left.")
    
    # If we get here, player ran out of attempts
    print(f"\n😔 Game Over, {player_name}!")
    print(f"The number I was thinking of was {secret_number}")
    print("Better luck next time! 🎮")
    return False  # Player lost

def ask_play_again():
    """Ask if the player wants to play another game"""
    while True:
        play_again = input("\nWould you like to play again? (yes/no): ").lower()
        if play_again in ['yes', 'y', 'yeah', 'yep']:
            return True
        elif play_again in ['no', 'n', 'nope']:
            return False
        else:
            print("Please answer 'yes' or 'no'")

def main():
    """Main program function"""
    games_played = 0
    games_won = 0
    
    print("Starting the Number Guessing Game!")
    
    while True:
        games_played += 1
        won = play_game()
        
        if won:
            games_won += 1
        
        if ask_play_again():
            print("\n" + "="*50)
            print("Starting a new game!")
            print("="*50)
        else:
            break
    
    # Show final statistics
    print("\n" + "🎮" * 20)
    print("GAME STATISTICS")
    print("🎮" * 20)
    print(f"Games played: {games_played}")
    print(f"Games won: {games_won}")
    if games_played > 0:
        win_percentage = (games_won / games_played) * 100
        print(f"Win percentage: {win_percentage:.1f}%")
    
    print("\nThanks for playing! Keep practicing your programming! 💻")

# This is where the program starts running
if __name__ == "__main__":
    main()

"""
CHALLENGES FOR ADVANCED STUDENTS:

1. EASY MODIFICATIONS:
   - Change the number range (1-50 or 1-200)
   - Change the maximum number of attempts
   - Add more encouraging messages

2. MEDIUM MODIFICATIONS:
   - Add difficulty levels (Easy: 1-50, Medium: 1-100, Hard: 1-200)
   - Keep track of the best score (fewest attempts)
   - Add a timer to see how fast you can guess

3. HARD MODIFICATIONS:
   - Let the computer guess YOUR number
   - Add a two-player mode
   - Create a graphical version using tkinter
   - Save high scores to a file

DEBUGGING PRACTICE:
If something doesn't work:
1. Read the error message carefully
2. Check for typos in variable names
3. Make sure indentation is correct
4. Test small parts of the code separately
5. Ask for help if you're stuck!

Remember: Every programmer makes mistakes. The important thing is to learn from them! 🚀
"""

