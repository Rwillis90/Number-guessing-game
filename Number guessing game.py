import random
secret_number = random.randint(1,10)
guess = 0
attempts = 0
while guess != secret_number:
    attempts += 1
    guess = int(input("Guess a number between 1 and 10: "))
    if guess > secret_number:
        print("Too high!")
    elif guess < secret_number:
        print("Too low!")
print("You got it! It took you", attempts, "guesses")
