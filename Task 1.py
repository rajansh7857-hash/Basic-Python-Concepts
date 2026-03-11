# Task 1: Perform Basic Mathematical Operations

# Tasking two numbers as input from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Performing basic operations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

# Checking division by zero
if num2 != 0:
    division = num1 / num2
else:
    division = "Undefined (Division by zero is not allowed)"

# Displaying results
print("\nResults:")
print(f"Addition: {addition}")
print(f"Subtraction: {subtraction}")
print(f"Multiplication: {multiplication}")
print(f"Division: {division}")