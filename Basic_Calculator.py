def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def mul(x, y):
    return x * y

def div(x, y):
    if y == 0:
        return "Error: Division by zero"
    else:
        return x / y

def calculator():
    print("Select the operation you want to perform")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

while True:
    calculator()
    choice = input("Enter choice (1/2/3/4): ")

    if choice in ['1', '2', '3', '4']:
        num1 = float(input("Enter the first value: "))
        num2 = float(input("Enter the second value: "))

        if choice == '1':
            print(f"{num1} + {num2} = {add(num1, num2)}")
        elif choice == '2':
            print(f"{num1} - {num2} = {sub(num1, num2)}")
        elif choice == '3':
            print(f"{num1} * {num2} = {mul(num1, num2)}")
        elif choice == '4':
            print(f"{num1} / {num2} = {div(num1, num2)}")
    else:
        print("Invalid choice")

    next_calculation = input("Do you want to continue? (yes/no): ")
    if next_calculation.lower() != 'yes':
        print("Exit")
        break
