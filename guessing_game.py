# Number Guessing Game Concept
secret_number = 7  # (Later on, you can make this random!)
guess = 0
attempts = 0

print("--- Welcome to the Number Guessing Game! ---")
print("Guess a number between 1 and 10.")

# Keep looping as long as the guess does not match the secret number
while guess != secret_number:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print(f"🎉 Correct! You guessed the number in {attempts} attempts.")
