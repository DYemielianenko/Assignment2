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
          "\nTo stop the running game type 'stop' and to end the session type 'end' at any time."
          "\nNow, let's begin!")
elif status == "yes":
    print("Okay then, let's start!")

# main logic / cycle
while status != "end":
    print("^" * 60, "\n")
    score = 0
    number = random.randint(1,50)
    test = [str(number), "stop", "end"]
    status = input("Input your guess: ").lower()
    while status not in test:
        if status.isdigit():
            status = int(status)
            if 1 <= status <= 50:
                score += 1
                if int(status) < number:
                    print("You should try a bigger number.")
                elif int(status) > number:
                    print("You should try a smaller number.")
                status = input("Input your next guess: ").lower()
            else:
                status = input("Try again: ").lower()
        else:
            status = input("Try again: ").lower()
    if status == str(number):
        print("Congratulations! You guessed the number!"
              f"\nYour score is {score}. Do you want to play again?")
    elif status == "stop":
        print("Okay. Do  you want to play again?")
    elif status == "end": break
    status = input("Input 'end' to end session. Input anything else to continue: ")
