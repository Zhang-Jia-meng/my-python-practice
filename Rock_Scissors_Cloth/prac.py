
import random

user_choice = input("R, S or C:").upper()

if user_choice not in ("R","S","C"):
	print("Invalid choice!")
else:
	choice = {1:"R", 2:"S", 3:"C"}
	computer_choice = choice[random.randint(1,3)]
	if user_choice == computer_choice:
		print("It's a draw!")
	elif user_choice + computer_choice in ("RS", "SC", "CR"):
		print("You win!")
	else:
		print("You lose!")