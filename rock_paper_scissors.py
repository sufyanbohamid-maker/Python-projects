import random
name = input("Enter your name: ")
print(f"Hi 👋 {name} welcome To this simple fun Game. You have to choice one of these: \n[rock, paper or scissors]\nAnd I will choose Too, And we will see who's the winner.\nNote: if you wanna To exit, just enter *exit*\nAre you ready? Let's Go!")
computer_score = 0
player_score = 0
Draws = 0
while True:
	secret = random.choice(["rock", "paper", "scissors"])
	choice = input("Enter your choice: [rock, paper or scissors]: ").lower().strip()
	if choice == "exit":
		print(f"You won: {player_score} times\nI won: {computer_score} times\nDraws: {Draws} times\nThanks for playing! See you later 👋 !")
		break
	elif choice not in ["rock", "paper", "scissors", "exit"]:
		print("Please choose one of these❗️: [paper, rock, scissors or exit]")
	elif choice == secret:
		print(f"I choose: {secret}\nDraw!")
		Draws += 1
	elif choice == "paper" and secret == "scissors":
		print(f"I choose: {secret}\nI win!")
	elif choice == "rock" and secret == "paper":
		print(f"I choose: {secret}\nI win!")
		computer_score += 1
	elif choice == "scissors" and secret == "rock":
		print(f"I choose: {secret}\nI win!")
		computer_score += 1
	else:
		print(f"I choose: {secret}\nYou win!")
		player_score += 1	
