import random 

secret = random.randint(1, 20)

guess = 0
tries = 0

while guess != secret:
      guess = int(input("Guess a number from 1 to 20: "))
      tries = tries + 1

      if guess < secret: 
           print("Too low")
           