import random
print("You have 5 rounds\n")
c,u,d=0,0,0

def check(comp , player):    
     if (comp == player):
        return 0
     elif (player ==1 and comp ==3):
        return -1
     elif (player ==2 and comp ==1):
        return -1
     elif (player == 3 and comp ==2):
        return -1
     else:
        return 1
    

for i in range(1,6):
    
    print(F"Round : {i}\n")
    comp = random.randint(1,3)
    player = int(input("Enter your choice : \n1> for snake\n2> for water \n3> for gun \n"))
    p = check (comp ,player)
    if (p == 0):
     print("Draw")
     print(F"\ \n Round left :{5-i}\n")
     d += 1
    elif(p==-1):
       print(F"\n You Lose \n Computer Won \n Round left :{5-i}\n")
       c += 1
    elif (p==1):
       print(F" \n You Won \n Computer Lose \n Round left :{5-i}\n")
       u += 1
    else:
       None

if (u >c):
   print(F"\n Your score is:{u}\n Computer score is:{c}\n Draw matches{d} \n.\n Finally you won")
elif (u==c):
   print(F"\n Your score is:{u}\n Computer score is:{c}\n Draw matches{d} \n.\n Match Tie")
else:
   print(F"\n Your score is:{u}\n Computer score is:{c}\n Draw matches{d} \n.\n Computer won")