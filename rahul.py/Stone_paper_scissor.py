import random
c=0
turns = ['Stone','Paper','Scissor']
for i in range(1,4):
 print(f"******************************************************       Round : {i}           *******************************")
 print("Enter the choice from",turns)
 player = input().title()
 computer = random.choice(turns)
 match(player):
    case 'Stone':
        print(f"Your choice is : {player}\nComputer's choice is : {computer}")
        result = 'Win' if(computer == 'Scissor') else 'Lose' if(computer == 'Paper') else 'Draw' if(computer=='Stone') else None
        print(f"Match\"{result}\"")
        c+= 1 if result =='Win'else 0
    case 'Paper':
        print(f"Your choice is : {player}\nComputer's choice is : {computer}")
        result = 'Win' if(computer == 'Stone') else 'Lose' if(computer == 'Scissor') else 'Draw' if(computer=='Paper') else None
        print(f"Match\"{result}\"") 
        c+= 1 if result=='Win'else 0  
    case 'Scissor':
        print(f"Your choice is : {player}\nComputer's choice is : {computer}")
        result = 'Win' if(computer == 'Paper') else 'Lose' if(computer == 'Stone') else 'Draw' if(computer=='Scissor') else None
        print(f"Match\"{result}\"")
        c+= 1 if result=='Win'else 0
    case _ :
        raise ValueError("Choice should be from 'Stone','Paper','Scissor'") 
print(F"\nFinal score is : {c}")