# Making the exam *********************************************************************************************************

n = int(input("Enter the number of questions : "))
c =0

questions = [None for _ in range(n)]
options = [[None for _ in range(4) ] for _ in range(n)]
answers = [None for _ in range(n)]
# questions,options,answers = [None for _ in range(n)],[[None for _ in range(4) ] for _ in range(n)],[None for _ in range(n)]

def entering():
 for i in range(n):
    questions[i] =str(input(f"Enter the {i +1} Question : \n"))
    for j in range(4):
        options[i][j] = str(input(f"Enter the {j+1} Option : \n").title())
    answers[i] = str(input(f"Enter the correct Answer of this question : \n").title())

    
 #Displaying the question Paper *****************************************************************************************

def display():
 for i in range(n):
    print(f"Question {i+1} is : {questions[i]}")
    for j in range(4):
        print(f"options are : \n {j+1}: {options[i][j]}")
    print("Correct answer is :" ,answers[i])

# Checking of the answer sheet **********************************************************************************************

def checking():
 for i in range(n):
    print(f"Question {i+1} is : {questions[i]}")
    for j in range(4):
        print(f"options are : \n {j+1}: {options[i][j]}")
    selection = input("Enter your answer : ")
    if selection == answers[i]:
        print(f"The correct answer is : {answers[i]}")
        c += 1
        print(f" 'Your score is {c}'  ")
    else:
        print("Oops, You Entered the wrong answer")
        print(f"The correct answer is : {answers[i]}")
        print(f" 'Your score is {c}'  ")


print("Game over")
print(f"Final score is : {c}")
display()
checking()
entering()