import random
status = "none"

# Hello, name, rules
print("Welcome to the Guess The Number!")
name = input("To continue, input your name: ")
print(f"Hello, {name}! Do you know the rules?")
while status != "yes" and status != "no":
    status = input("Answer 'yes' or 'no': ").lower()
if status == "no":
    print("The goal of the game is to guess a number (1 to 50)."
          "\nAfter every guess the computer will suggest to guess bigger or smaller."
          "\nEach attempt counts towards your score."
          "\nNow, let's begin!")
elif status == "yes":
    print("Okay then, let's start!")
print("^"*70, "\n")

