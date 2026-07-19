#DICE PROGRAM
import random
playerone_score=0
playertwo_score=0
for i in range (1,4):
    x=random.randint(1,6)
    if i%2!=0:
        playerone_score+=x
    elif i%2==0:
        playertwo_score+=x
    print("p1 score is=",playerone_score)
    print("p2 score is=",playertwo_score)
if playerone_score>playertwo_score:
        print("congratulation playerone")
elif playerone_score>playertwo_score:
        print("congratulation playertwo")
else:       
        print("game draw")
            