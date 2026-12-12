print("How long does it take each planet in the solar system to complete a rotation around itself and around the sun ☀️ ?")
print("Planets : [Mercury 🌑 , Venus, Earth 🌏 , Mars, Jubiter, Saturn 🪐 , Uranus, Neptune]")
print("Note : if you wanna exit, just enter *exit*")
while True:
	choice = input("Enter the Planet: ").lower().strip()
	if choice == "exit":
		break
	elif choice not in ["mercury", "venus", "earth", "mars", "jubiter", "saturn", "uranus", "neptune"]:
		print("Please enter a planet from solar system")
	elif choice == "mercury":
		print("Duration of rotation around the axis: 58.6 earth day")
		print("Duration of rotation around the sun: 88 earth day")
	elif choice == "venus":
		print("Duration of rotation around the axis: 243 earth day")
		print("Duration of rotation around the sun: 224.7 earth day")
	elif choice == "earth":
		print("Duration of rotation around the axis: 23 hour, 56 minute")
		print("Duration of rotation around the sun: 365 earth day")
	elif choice == "mars":
		print("Duration of rotation around the axis: 24 hour, 37 minute")
		print("Duration of rotation around the sun: 687 earth day")
	elif choice == "jubiter":
		print("Duration of rotation around the axis: 9 hours, 55 minute")
		print("Duration of rotation around the sun: 11,86 earth year")
	elif choice == "saturn":
		print("Duration of rotation around the axis: 10 hours, 33 minute")
		print("Duration of rotation around the sun: 29.45 earth year")
	elif choice == "uranus":
		print("Duration of rotation around the axis: 17 hour, 14 minute")
		print("Duration of rotation around the sun: 84 earth year")
	elif choice == "neptune":
		print("Duration of rotation around the axis: 16 hour, 6 minutes")
		print("Duration of rotation around the sun: 164.8 earth year")
