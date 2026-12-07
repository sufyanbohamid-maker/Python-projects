while True:

    number1 = int(input("Enter first number: "))
    number2 = int(input("Enter second number: "))
    calcul = input("Enter the calculator [+,-,*,/]: ")

    def numbers(num1, num2):

        if calcul == "+":
            return num1 + num2

        elif calcul == "-":
            return num1 - num2

        elif calcul == "*":
            return num1 * num2

        elif calcul == "/":
            return num1 / num2

        else:
            return "Invalid operator"

    result = numbers(number1, number2)

    print("Result:", result)
