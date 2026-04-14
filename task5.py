secret_number=7
guess=0

while guess!= secret_number:
    guess=int(input("Guess a number between 1 and 10:"))

    if guess==secret_number:
        print("Correct!")
    else:
        print("Try again")