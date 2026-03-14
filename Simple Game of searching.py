# Adventure Game of School Class
name = input("Type Your name: ")
print("Welcome ",name, "to this adventure!")
answer = input("You are in a dirt road, it has come to an end and you can go left and right. Which way you would like to go?").lower()
if answer == 'left':
    answer=input("You come to a river, you can walk around it or swim across? Type walk to walk around it or swim across.").lower()
    if answer == 'walk':
        print("You walked for many miles, ran out of water and lost the game.")
    elif answer == 'swim':
        print("You swam across and were eatan by an alligator.")
    else:
        print("Not a valid option. You lose.")
    
elif answer == 'right':
    answer = input("You come to a bridge, it looks wobbly, do you want to cross it or head back?(cross/Back)").lower
    if answer == ' back':
        print("You go back and lost the game.")
    elif answer == 'cross':
        answer = input("You cross the bridge and met a stranger. Do you talk to them(yes/no)").lower
        if answer == 'yes':
            print("You talk to the stranger and they give you the gold and you win the game.")
        elif answer == 'no':
            print("You should have talk to the stranger and they will reward you. You don't do that. So you lost the game")
        else:
            print("Your input is invalid!")

else:
    print("Not a valid option. You lose.")