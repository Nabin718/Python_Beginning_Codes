# Number guessing game in python Programming: 12:44
# import random will give the code to generate the random numbers.
import random
# The following code will generate the numbers from 0 to 10. Here 0 is starting point and 11 is taken as the python will not take last number.
print("Welcome to Number Guessing Game!")
upper_number = input("Enter the number greater than 0 and not less than 0: ")
upper_number=int(upper_number)
if upper_number <= 0:
    print("Enter the number again by reading the above condition: ")
random_number = random.randrange(0,upper_number)
guesses = 0
number = input("Guess the number in between 0 and " +str(upper_number) + " ")
number = int(number)
while True:
    guesses = guesses + 1
    if number == random_number:
        print("You guess it correctly.")
        break
    elif number < random_number:
        print("Enter the number greater than previous entered number: ")
        number = input("guess the number: \n")
        number = int(number)
        continue
    else:
        print("Enter the number less than previous entered number: \n")
        number=input("guess the number: \n")
        number=int(number)
        continue
print("The number of guesses that you take to guess is correctly is " + str(guesses) + ".")
print("Thanks for playing the game.")