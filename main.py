# Number guessing game using the random module, loops and conditionals.
import random                              # random number ke liye module

secret = random.randint(1, 100)            # computer ka chhupa number (1 se 100)
attempts = 0                               # koshish gin'ne ke liye counter

while True:                                # tab tak chalao jab tak sahi na ho
    guess = int(input("Guess (1-100): "))  # input string hota hai, int mein badla
    attempts += 1                          # har guess par counter badhao

    if guess < secret:                     # chhota guess
        print("Too low")
    elif guess > secret:                   # bada guess
        print("Too high")
    else:                                  # barabar hai, jeet gaye
        print("Correct! Attempts:", attempts)
        break                              # loop yahin rok do
