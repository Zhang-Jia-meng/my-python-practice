
import random

total=0
win=0
lose=0
draw=0

while True: # The "T" should be uppercase!

	user_choice = input("R, S, C or Q:").upper()
	
	if user_choice == "Q":
		print("Total:",total,"; Win:",win,"; Draw:",draw, "; Lose:",lose)
		break

	if user_choice not in ("R","S","C"):
		print("Invalid choice!")
		continue

	choice = {1:"R", 2:"S", 3:"C"}
	computer_choice = choice[random.randint(1,3)]
	total +=1
	
	if user_choice == computer_choice:
		draw +=1
		print("It's a draw!")
	elif user_choice + computer_choice in ("RS", "SC", "CR"):
		win +=1
		print("You win!")
	else:
		lose +=1
		print("You lose!")

