from datetime import datetime

n = datetime.now()

name=input("\n Enter your name for better experience : ").title()
hour = int(n.strftime('%H'))
greet = "Good morning" if hour < 12 else "Good afternoon" if hour < 18 else "Good evening"
print(f"\nHello,\nMr.{name}, {greet}")

with_names = n.strftime('%A,%B %d,%Y')
print(f"\nHey {name}, its :" , with_names)

full = input( "\n Press 'Enter' to know full Clock detail :")
if full == '':
    Full_time1 = n.strftime("%H:%M:%S (%p)") 
    Full_time2 = n.strftime("%A/%B %d/%Y")
    print(f"\nToday is: {Full_time2} \nClock hitting: {Full_time1} \n ")

else: print(f" Good sleep , Mr. {name}")