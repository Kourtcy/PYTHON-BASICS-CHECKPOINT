import random

secret_number = random.randint(1, 100)


guess = None  # to start the loop

while guess != secret_number:
    guess = int(input("Enter your guess: "))  # get input and convert to integer

    if guess < secret_number:
        print("Your guess is too low. Guess again.")
    elif guess > secret_number:
        print("Your guess is too high. Guess again.")
    else:
        print("Congratulations! You guessed the number correctly!")




