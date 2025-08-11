import random

print("Welcome to Number Guessing Game!")
number = random.randint(1, 10)

while True:
    guess = int(input("Guess a number between 1 and 10: "))
    
    if guess == number:
        print("🎉 Correct! You guessed it!")
        break
    else:
        print("❌ Wrong guess, try again!")
