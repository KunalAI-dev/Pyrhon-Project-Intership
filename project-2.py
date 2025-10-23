import random

def get_difficulty_range():
    """Select difficulty and return range of numbers."""
    print("\nSelect Difficulty Level:")
    print("1. Easy   (1 - 10)")
    print("2. Medium (1 - 50)")
    print("3. Hard   (1 - 100)")

    while True:
        choice = input("Enter your choice (1/2/3): ").strip()
        if choice == '1':
            return 1, 10
        elif choice == '2':
            return 1, 50
        elif choice == '3':
            return 1, 100
        else:
            print("Invalid choice. Please select 1, 2, or 3.")

def play_game():
    """Play one round of the number guessing game."""
    low, high = get_difficulty_range()
    secret_number = random.randint(low, high)
    attempts = 0

    print(f"\nI'm thinking of a number between {low} and {high}...")
    
    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < low or guess > high:
                print(f"Out of range! Please guess between {low} and {high}.")
            elif guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"🎉 Correct! You guessed it in {attempts} attempts.")
                return attempts
        except ValueError:
            print("Invalid input! Please enter a number.")

def main():
    print("=== Welcome to the Number Guessing Game ===")
    best_score = None

    while True:
        attempts = play_game()

        # Track best (lowest) attempts
        if best_score is None or attempts < best_score:
            best_score = attempts
            print(f"🏆 New best score: {best_score} attempts!")

        # Replay option
        replay = input("\nDo you want to play again? (y/n): ").strip().lower()
        if replay != 'y':
            print("\nThanks for playing! Your best score was:", best_score)
            break

if __name__ == "__main__":
    main()
