import random

turns = ['S','W','G']
print("Enter the choice from",turns)
player = input().title()
computer = random.choice(turns)

match(player):
    case 'S':
        print(f"Your choice is : {player}\nComputer's choice is : {computer}")
        result = 'Win' if(computer == 'W') else 'Lose' if(computer == 'G') else 'Draw' if(computer=='S') else None
        print(f"You\"{result}\"")
    case 'W':
        print(f"Your choice is : {player}\nComputer's choice is : {computer}")
        result = 'Win' if(computer == 'G') else 'Lose' if(computer == 'S') else 'Draw' if(computer=='W') else None
        print(f"You\"{result}\"")   
    case 'G':
        print(f"Your choice is : {player}\nComputer's choice is : {computer}")
        result = 'Win' if(computer == 'S') else 'Lose' if(computer == 'W') else 'Draw' if(computer=='G') else None
        print(f"You\"{result}\"")
    case _ :
        raise ValueError("Choice should be from 'S','W','G'")
    