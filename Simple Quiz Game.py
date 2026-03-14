# Writing the Quiz Game and printing your score.
print("Your Quiz games starts from now.")
print("Your spelling error will results in wrong answer so write carefully.\n")
name=input("Enter your name:")
score=0
print("Question No.1\n")
Question1=input("What is the capital city of Nepal?\n")
if Question1.lower() == 'kathmandu' :
    print("correct")
    score=score+1
else:
    print("incorrect")
Question2=input("Which is the biggest country in the world in terms of area?\n")
if Question2.lower() == 'russia':
       print("correct")
       score=score+1
else:
    print("incorrect")
Question3=input("What is the nation animal of Nepal?\n")
if Question3.lower() == 'cow':
        print("correct")
        score=score+1
else:
    print("incorrect")
print("The total obtained marks by "+name+" is "+str(score))
print("Congratulations, You have done your best and thanks for playing the game.")
