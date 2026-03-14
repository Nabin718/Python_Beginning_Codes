# Multiplayer game where a person rolls the dice and choose how many times do you want to roll and if you get 1 no more chances and next player can play.
import random 
# This function will ruturn the random number from 1 to 6.
def rolling_dice_outcome():
    return random.randrange(1,7)

# The variable number_of_players take the number of players that wants to play the dice game.
number_of_players = input("Enter the number of players do you want to play? ")

players=[]
for x in range(int(number_of_players)):
    players[x] = input("Enter your name: ")
print(players)
 
    
# This function asks the user for what many times that they want to roll the dice.
def no_of_chances():
    chances = input("Enter the number of chances do you want to roll the dice? ")
    chances = int(chances)
    return chances

# This function tell will take the return value from the no_of_chances() function and loops starts.
final_score = 0
partial_score = 0
def looping_items(chances):

    for chance in range(chances):
        dice_value = rolling_dice_outcome()
        dice_value = int(dice_value)
        
        if dice_value == 1: 
            partial_score = 0
            break

        else:
            partial_score = partial_score + dice_value

    final_score = final_score + partial_score
    return final_score

# This function will tell if the value is equal to 50 or not, the player who got to 50 first will win.
def check_result():
    Winner =  '' 



