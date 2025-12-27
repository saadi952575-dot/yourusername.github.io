def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    return x / y

def calculator():
    print("\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Exit")
    choice = input("Enter your choice: ")

    if choice == '5':
        return False  # Exit the calculator

    if choice in ['1', '2', '3', '4']:
        num1 = float(input("Enter your 1st number: "))
        num2 = float(input("Enter your 2nd number: "))

        if choice == '1':
            print(f"The sum of {num1} and {num2} is {add(num1, num2)}")
        elif choice == '2':
            print(f"The subtraction of {num1} and {num2} is {subtract(num1, num2)}")
        elif choice == '3':
            print(f"The multiplication of {num1} and {num2} is {multiply(num1, num2)}")
        elif choice == '4':
            if num2 == 0:
                print("Error: Can't divide by zero!")
            else:
                print(f"The division of {num1} and {num2} is {divide(num1, num2)}")
    else:
        print("Invalid Choice!")

    return True  # Continue calculator

# Main loop
continue_calc = True
while continue_calc:
    continue_calc = calculator()
    if continue_calc:
        a = input("Do you want to perform another calculation (y/n)?: ").lower()
        if a != 'y':
            break
