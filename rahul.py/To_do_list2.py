from pathlib import Path as p

todo_list = p("Todo_list.txt")
todo_list.touch(exist_ok = True)

def add_tasks():
    try:
     n = int(input("Enter the number of tasks : "))
     with todo_list.open("a") as f:
      for i in range(n):
       print("Enter the task")
       f.write(F"{i+1}. {input()}\n")
    except ValueError:
       print("Enter the valid Value")

def view_task():
  with todo_list.open("r") as f:
    text = f.read()
  if text:
   print(f" Your Todo List is: \n {text}")
  else:
    print("Your list is empty \n")

def main():
    print("Here is your options \n 1. Add the task (Press 1) \n 2. View thw task (Press 2) \n ")
  
    try:
        choice = int(input().strip())
        if choice == 1:
            add_tasks()
        elif choice == 2:
            view_task()
        else:
            print("Error: Invalid choice. Please select 1 or 2.")
    except ValueError:
        print("Error: Input must be a number.")

if __name__ == "__main__" : 
   main()