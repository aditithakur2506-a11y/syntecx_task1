import random

def choose_difficulty():
    print("\nSelect difficulty level:")
    print("1. Easy (1-10)")
    print("2. Medium (1-50)")
    print("3. Hard (1-100)")
    while True:
        choice = input("Enter 1, 2, or 3: ")
        if choice == '1':
            return 10
        elif choice == '2':
            return 50
        elif choice == '3':
            return 100
        else:
            print("Invalid choice. Try again.")

def play_game():
    range_limit = choose_difficulty()
    number_to_guess = random.randint(1, range_limit)
    attempts = 0

    print(f"\nI have selected a number between 1 and {range_limit}. Can you guess it?")
    
    while True:
        guess = input("Enter your guess: ")
        
        if not guess.isdigit():
            print("Please enter a valid number.")
            continue

        guess = int(guess)
        attempts += 1

        if guess < number_to_guess:
            print("Higher! Try again.")
        elif guess > number_to_guess:
            print("Lower! Try again.")
        else:
            print(f"Congratulations! You guessed the number in {attempts} attempts.")
            return attempts

def main():
    best_attempts = None

    while True:
        attempts = play_game()
        
        if best_attempts is None or attempts < best_attempts:
            best_attempts = attempts
            print(f"New best score: {best_attempts} attempts!")
        else:
            print(f"Best score so far: {best_attempts} attempts.")

        replay = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if replay != 'yes':
            print("Thanks for playing! Goodbye!")
            break

if __name__ == "__main__":
    main()
