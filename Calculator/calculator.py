num1 = float(input("First number: "))
num2 = float(input("Second number: "))

print("1 Add  2 Subtract  3 Multiply  4 Divide")
choice = input("Choose: ")

match choice:
    case "1":
        result = num1 + num2
    case "2":
        result = num1 - num2
    case "3":
        result = num1 * num2
    case "4":
        result = num1 / num2
    case _:
        print("Invalid choice")
        exit()

print(round(result, 2))