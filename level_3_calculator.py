# Function to perform addition
def add(a, b):
    # Return the sum of two numbers
    return a + b


# Function to perform subtraction
def subtract(a, b):
    # Return the difference of two numbers
    return a - b


# Function to perform multiplication
def multiply(a, b):
    # Return the product of two numbers
    return a * b


# Function to perform division
def divide(a, b):
    # Check if denominator is zero
    if b == 0:
        return "Error: Cannot divide by zero"

    # Return the division result
    return a / b


# Main function for calculator
def calculator():
    # Display available operations
    print("=== CLI Calculator ===")
    print("Operations: +  -  *  /")

    # Take user input
    num1 = float(input("Enter first number: "))
    operator = input("Enter operator: ")
    num2 = float(input("Enter second number: "))

    # Perform operation based on user input
    if operator == "+":
        result = add(num1, num2)

    elif operator == "-":
        result = subtract(num1, num2)

    elif operator == "*":
        result = multiply(num1, num2)

    elif operator == "/":
        result = divide(num1, num2)

    else:
        result = "Invalid operator"

    # Display result
    print("Result:", result)


# Run the calculator program
calculator()