# This function adds two numbers
def add(x, y):
    return x + y

# This function subtracts two numbers
def subtract(x, y):
    return x - y

# This function multiplies two numbers
def multiply(x, y):
    return x * y

# This function divides two numbers
def divide(x, y):
    if y == 0:
        return "Error! Cannot divide by zero."
    return x / y
def show_menu():
    print("\nWelcome to My Calculator!")
    print("Choose what you want to do:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
while True:
    show_menu()  # Show the menu
    choice = input("Enter your choice (1/2/3/4/5): ")

    # If they want to exit
    if choice == '5':
        print("Goodbye!")
        break  # Stop the loop

    # Ask for numbers
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # Do the operation based on their choice
    if choice == '1':
        print("Result:", add(num1, num2))
    elif choice == '2':
        print("Result:", subtract(num1, num2))
    elif choice == '3':
        print("Result:", multiply(num1, num2))
    elif choice == '4':
        print("Result:", divide(num1, num2))
    else:
        print("Wrong choice! Try again.")
