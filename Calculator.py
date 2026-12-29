def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    if num2 == 0:
        return "Error! Division by zero."
    else:
        return num1 / num2

def average(num1, num2):
    return (num1 + num2) / 2

while True:

    print("\n====== Simple Calculator ======")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Average")
    print("6. Exit")

    choice = input("Enter choice (1/2/3/4/5/6): ")
    
    if choice == "6":
        print("Exiting the calculator. Goodbye!")
        break

    if choice not in ["1", "2", "3", "4", "5"]:
        print("Invalid choice. Please try again.")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError as e:
        print("Invalid input. Please enter numeric values only.",e)
        continue

    if choice == "1":
        print(num1, "+", num2, "=", add(num1, num2))

    elif choice == "2":
        print(num1, "-", num2, "=", subtract(num1, num2))

    elif choice == "3":
        print(num1, "*", num2, "=", multiply(num1, num2))

    elif choice == "4":
        print(num1, "/", num2, "=", divide(num1, num2))

    elif choice == "5":
        print("Average of", num1, "and", num2, "is", average(num1, num2))




    