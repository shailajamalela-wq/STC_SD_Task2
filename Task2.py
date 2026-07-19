import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

print("Welcome to the Guess the Number Game!")
print("I have selected a number between 1 and 100.")

while True:
    # Get the user's guess
    guess = int(input("Enter your guess: "))

    # Compare the guess with the secret number
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed the correct number.")
        break