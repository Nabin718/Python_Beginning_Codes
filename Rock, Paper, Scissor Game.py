import random
# This is the Rock, Paper, Scissors Game.
computer_wins = 0
user_wins = 0
draw_games = 0
computer_choice = " "
user_choice = " "
value = " "
while value != 'quit':
    random_number = random.randrange(0,3)
    if(random_number == 0):
        computer_choice = 'rock'
    elif random_number == 1:
        computer_choice = 'paper'
    else:
        computer_choice = 'scissor'
    user_choice = input("\nEnter your choice 'rock', 'paper, 'scissor': ")
    if user_choice.lower() == computer_choice :
        print("Both the user and computer choice become same so play again.")
        draw_games = draw_games + 1
        
    elif user_choice.lower() =='rock' and computer_choice == 'paper':
        print("Computer wins!!")
        computer_wins = computer_wins + 1
    elif user_choice.lower() == 'rock' and computer_choice == 'scissor':
        print("User wins!!")
        user_wins = user_wins + 1
    elif user_choice.lower() == 'paper' and computer_choice == 'scissor':
        print("Computer wins!!")
        computer_wins = computer_wins + 1
    elif user_choice.lower() == 'paper' and computer_choice == 'rock':
        print("User wins!!")
        user_wins = user_wins + 1
    elif user_choice.lower() == 'scissor' and computer_choice == 'rock':
        print("Computer wins!!")
        computer_wins = computer_wins + 1
    elif user_choice.lower() == 'scissor' and computer_choice == 'paper':
        print("User wins!!")
        user_wins = user_wins + 1
    else:
        print("The input you are providing is not according to the request.")
    value=input("Enter 'quit' to quit the game: ")
print("The total number of games that the computer wins are " + str(computer_wins) + ".")
print("The total number of games that the user wins are " + str(user_wins) + ".")
print("The number of games that are drawn are " + str(draw_games)+ ".")