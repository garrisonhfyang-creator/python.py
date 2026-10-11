
Here is an expanded, feature-rich version of the traditional guessing game!

This version includes:

Difficulty Levels: Choose between Easy (1–50), Medium (1–100), and Hard (1–200).

Attempt Limits: A restricted number of tries based on your chosen difficulty.

Score/High Score Tracking: Keeps track of your best score (fewest attempts) during your session.

Play Again Option: Allows you to play multiple rounds without restarting the script.

Python
import random


def get_difficulty():
  print("\nSelect Difficulty:")
  print("1. Easy (1 - 50, 10 attempts)")
  print("2. Medium (1 - 100, 7 attempts)")
  print("3. Hard (1 - 200, 5 attempts)")

  while True:
    choice = input("Enter choice (1, 2, or 3): ").strip()
    if choice == "1":
      return 50, 10, "Easy"
    elif choice == "2":
      return 100, 7, "Medium"
    elif choice == "3":
      return 200, 5, "Hard"
    else:
      print("Invalid choice. Please enter 1, 2, or 3.")


def guessing_game():
  print("=" * 40)
  print("       WELCOME TO THE ULTIMATE       ")
  print("         NUMBER GUESSING GAME        ")
  print("=" * 40)

  best_score = None

  while True:
    max_range, max_attempts, diff_name = get_difficulty()
    secret_number = random.randint(1, max_range)
    attempts = 0

    print(
        f"\n[Mode: {diff_name}] I'm thinking of a number between 1 and"
        f" {max_range}."
    )
    print(f"You have {max_attempts} attempts to find it. Good luck!\n")

    won = False
    while attempts < max_attempts:
      try:
        remaining = max_attempts - attempts
        prompt = (
            f"Attempt {attempts + 1}/{max_attempts} ({remaining} left) - Take a"
            " guess: "
        )
        guess = int(input(prompt))
        attempts += 1

        if guess < secret_number:
          print("  📉 Too low!")
        elif guess > secret_number:
          print("  📈 Too high!")
        else:
          print(f"\n🎉 Correct! You found {secret_number} in {attempts} tries!")
          won = True
          # Update best score
          if best_score is None or attempts < best_score:
            best_score = attempts
            print("🏆 New session best score!")
          break
      except ValueError:
        print("⚠️ Please enter a valid integer.")

    if not won:
      print(f"\n❌ Game Over! The secret number was {secret_number}.")

    if best_score is not None:
      print(f"🌟 Current Best Score (Fewest Tries): {best_score}")

    # Ask to play again
    play_again = (
        input("\nWould you like to play another round? (y/n): ")
        .strip()
        .lower()
    )
    if play_again != "y":
      print("\nThanks for playing! Goodbye!")
      break


if __name__ == "__main__":
  guessing_game()
