# Codmetric Task 2 - Number Guessing Game
import random

def play():
    print("Welcome to the Number Guessing Game!")
    target = random.randint(1, 100)
    attempts = 0
    while True:
        try:
            guess = int(input("Guess a number (1-100): "))
        except ValueError:
            print("Please enter an integer.")
            continue
        attempts += 1
        if guess < target:
            print("Too low! Try again.")
        elif guess > target:
            print("Too high! Try again.")
        else:
            print(f"🎉 Correct! You guessed it in {attempts} attempts.")
            break

if __name__ == "__main__":
    play()
