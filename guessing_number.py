import random
name = input("Enter your name: ")
print(f"Hi 👋 {name} welcome To this simple fun Game. I will choose a number between 1 -> 100, and you you have to guess it.\nLet's Go!")
secret = random.randint(1, 100)
attemps = 0
while True:
    try:
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("please enter a number.")
        continue
    attemps += 1
    if guess == secret:
        print(f"Congratulations! You guessed the number: {secret}\nYou took: {attemps} attemps to find the number: {secret}.")
        break
    elif guess < secret:
        print("Too small! Try again")
    elif guess > secret:
        print("Too big! Try again")
