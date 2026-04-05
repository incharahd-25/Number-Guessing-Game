import random
number = random.randint(1,100)
print("Welcome to Number Guessing Game!")
print("Guess a Number between 1 and 100")
while True:
    guess = int(input("Enter your guess: "))
    if guess < number:
        print("Too low! Try again.")
    elif guess > number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed it right")
        break