import random
import time
import os

# Clear screen
def clear():
    os.system("cls" if os.name == "nt" else "clear")

# Colors
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
RESET = "\033[0m"

while True:
    clear()

    print(CYAN + "🎯 NUMBER GUESSING GAME 🎯" + RESET)
    print("-" * 35)

    secret_number = random.randint(1, 100)
    attempts = 0

    print(YELLOW + "I have selected a number between 1 and 100." + RESET)
    print("Try to guess it!\n")

    while True:
        try:
            guess = int(input(GREEN + "👉 Enter your guess: " + RESET))
            attempts += 1

            if guess < secret_number:
                print(CYAN + "📉 Too LOW! Try again.\n" + RESET)
            elif guess > secret_number:
                print(MAGENTA + "📈 Too HIGH! Try again.\n" + RESET)
            else:
                print(GREEN + f"\n🎉 Correct! You guessed it in {attempts} attempts 🏆" + RESET)
                break

        except ValueError:
            print(RED + "❌ Please enter a valid number!\n" + RESET)

    play_again = input("\n🔁 Play again? (y/n): ").lower()
    if play_again != "y":
        print(CYAN + "\n👋 Thanks for playing! Goodbye!\n" + RESET)
        time.sleep(1)
        break
