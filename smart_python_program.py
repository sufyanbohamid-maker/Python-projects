import random
name = input("Enter your name: ")
print(f"Hi 👋 {name}, I'm a simple Python program, I can do lots of things.")
print("(1 - number guessing Game 🎮 )\n(2 - rock-paper-scissors Game ✂️ 📄 🪨 )\n(3 - calculator ➕️ ➗️ 2️⃣ 4️⃣ )\n(4 - Exit)")
while True:
	choice_program = int(input("Enter Your choice [1,2,3,4]: "))
	if choice_program == 4:
		print("Good Bye 👋 ! See you Later!")
		break
	elif choice_program == 1:
		print("Great! Welcome To this simple fun Game 🎮 ! I will shoose a number between 1->100, and you have To guess it.\nAre you ready? Let's Go!")
		secret = random.randint(1, 100)
		attemps = 0
		while True:
			guess = int(input("Enter Your guess: "))
			if guess == secret:
				print(f"Congratulations🎉 ! You win! you Guessed the number: {secret}\nYou took: {attemps} attemps To find the number: {secret}")
				break
			elif guess > secret:
				print("Too big! try again")
				attemps += 1
			elif guess < secret:
				print("Too small! Try again")
				attemps += 1
	elif choice_program == 2:
		print("Great! Welcome To this simple Fun Game! you have to choice one of these ✂️ 📄 🪨: \n[ rock, paper or scissors ]\nNOTE: if you wanna to exit, just enter *exit*")	
		computer_score = 0
		player_score = 0
		while True:
			secret2 = random.choice(["rock", "paper", "scissors"])
			choice = input("Enter your choice [ rock, paper or scissors ]: ").lower().strip()
			if choice == "exit":
				print(f"I won: {computer_score}\nYou won: {player_score}\nGood Bye!")
				break
			elif choice not in ["rock", "paper", "scissors"]:
				print("please choice one of these: [rock, paper or scissors].")
			elif choice == secret2:
				print(f"I shoose: {secret2}\nDraw!")
			elif choice == "rock" and secret2 == "paper":
				print(f"I shoose: {secret2}\nI win!")
				computer_score += 1
			elif choice == "scissors" and secret2 == "rock":
				print(f"I shoose: {secret2}\nI win!")
				computer_score += 1
			elif choice == "paper" and secret2 == "scissors":
				print(f"I shoose: {secret2}\nI win!")
				computer_score += 1
			else:
				print(f"I shoose: {secret2}\nYou win!")
				player_score += 1
	elif choice_program == 3:
		print("Welcome To this simple smart calculator + × ÷ / 1 2 3 ".upper())
		while True:
			try:
				number1 = int(input("Enter first number: "))
				break
			except ValueError:
				print("There is an Error❗️,please enter a number.")
		while True:
			try:
				number2 = int(input("Enter second number: "))
				break
			except ValueError:
				print("There is an Error❗️,please enter a number.")
		while True:
				calculator = input("Enter calculator [+, -, *, /]: ")
				if calculator not in ["+", "-", "*", "/"]:
					print("There is an Error❗️,please enter the operation: [+, -, *, /].")
				else:
					break
		def calcul(num1, num2, oper):
			if oper == "+":
				return num1 + num2
			elif oper == "-":
				return num1 - num2
			elif oper == "*":
				return num1 * num2
			elif oper == "/":
				return num1 / num2
		result = calcul(number1, number2, calculator)
		print("Result: ",result)
