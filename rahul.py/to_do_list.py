from pathlib import Path as p

file = p("todo_list.txt")
if not file.is_file():
    o = open("todo_list.txt",'w')
    o.close()
    

def add():
    print("Enter the number of tasks you want to add : \n")
    n = int(input().strip())
    with open("todo_list.txt",'a') as f:
     for i in range(n):
      print("Enter the task")
      d = input()
      f.write(f"{d}\n")
   
def view():
    with open("todo_list.txt",'r') as f:
     print(f.read())

print("Here is your options \n 1. Add the task (Press 1) \n 2. View thw task (Press 2) \n ")
choice = int(input().strip())
if (choice == 1):
    add()
elif (choice == 2):
    view()
else:
    raise ValueError("You entered the wrong choice")