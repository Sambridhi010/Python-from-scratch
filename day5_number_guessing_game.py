import random as rand

secret=rand.randint(1,20)
i=int(input("Guess a number between 1 to 20: "))
attempt=1
while True:
    if secret==i:
        print(f"Correct! you guessed it in {attempt} atempts")
    elif secret>i:
        print("Guess a higher number")
    else:
        print("Guess a lower number")

   
    i=int(input("Guess again: "))
    attempt=attempt+1
    