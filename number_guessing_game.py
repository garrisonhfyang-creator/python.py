
import random


def guessing_game():
  print("Welcome to the Number Guessing Game!")
  print("I'm thinking of a number between 1 and 100.")

  # The computer picks a random number between 1 and 100
  secret_number = random.randint(1, 100)
  attempts = 0

  while True:
    try:
      # Get the player's guess
      guess = int(input("Take a guess: "))
      attempts += 1

      # Check the guess against the secret number
      if guess < secret_number:
        print("Too low! Try again.")
      elif guess > secret_number:
        print("Too high! Try again.")
      else:
        print(
            f"Congratulations! You found the number {secret_number} in"
            f" {attempts} attempts!"
        )
        break
    except ValueError:
      print("Please enter a valid integer.")


if __name__ == "__main__":
  guessing_game()
