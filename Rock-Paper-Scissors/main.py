import random

total=0	# The outermost layer has no indent 
win=0
draw=0
lose=0
invalid=0

dict_1 = {"R":"rock", "S":"scissors", "C":"cloth"}
print("\nThis is the game Rock-Scissors-Cloth")
print("\nWe use R for rock, S for scissors and C for cloth")
print("\nPlease type the corresponding letter  to show your choice:")

user_letter = input()
total +=1

if user_letter not in ("R", "S", "C"):
	print("Wrong Input!")
	invalid +=1
else:
	user_choice = dict_1[user_letter]
	
dict_2 = {1:"rock", 2:"scissors", 3:"cloth"}
rand_number = random.randint(1,3)
rand_choice = dict_2[rand_number]

print("Your choice is", user_choice, ", and the computer’s choice is", rand_choice)
	
	
if user_letter + str(rand_number) in ("R2", "S3", "C1"):
	print("You win!")
	win +=1
elif user_letter + str(rand_number) in ("R1", "S2", "C3"):
	print("It’s a draw!")
	draw +=1
else:
	print("You lose!")
	lose +=1

print("Total: ", total, "round(s). You win: ", win, "round(s).")

