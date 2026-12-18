# Guessing game

import random

number = random.randint(1,10)           # this fuction can guess the number automatically

print("Guess the number (1-10)")

Guess = int(input("Enter your guess: "))

if Guess == number:
    print("Correct! You Won!")
else:
    print("wrong guess!")
    print("The number was: ", number)       # this show the compilor guessing number