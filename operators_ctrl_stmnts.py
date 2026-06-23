
# TASK 1: Compare Two Integers (Function as requested)
def compare_two_integers(num1, num2):
    if num1 > num2:
        print(f"{num1} is larger")
    elif num2 > num1:
        print(f"{num2} is larger")
    else:
        print("Both numbers are equal")

n1 = int(input("Enter first integer: "))
n2 = int(input("Enter second integer: "))
compare_two_integers(n1, n2)


# TASK 2: Logical Operators (Range and String Check)
print("\n--- Task 2: Logical Operators ---")
test_num = int(input("Enter a number to check range (10-20): "))
test_str = input("Enter a string to validate: ")

# Condition 1: Check if number is between 10 and 20 inclusive
if test_num >= 10 and test_num <= 20:
    print(f"The number {test_num} is within the range.")
else:
    print(f"The number {test_num} is outside the range.")

# Condition 2: Check if string is not empty and length > 5
if test_str != "" and len(test_str) > 5:
    print("The string is valid (not empty and longer than 5 characters).")
else:
    print("The string is invalid.")


# TASK 3: Simple Calculator
print("\n--- Task 3: Simple Calculator ---")
operation = input("Enter operation (addition, subtraction, multiplication, division): ").strip().lower()
calc_num1 = float(input("Enter first number: "))
calc_num2 = float(input("Enter second number: "))

if operation == "addition":
    print(f"Result: {calc_num1 + calc_num2}")
elif operation == "subtraction":
    print(f"Result: {calc_num1 - calc_num2}")
elif operation == "multiplication":
    print(f"Result: {calc_num1 * calc_num2}")
elif operation == "division":
    if calc_num2 != 0:
        print(f"Result: {calc_num1 / calc_num2}")
    else:
        print("Error: Division by zero")
else:
    print("Error: Invalid operation")


# TASK 4: Age Classification
print("\n--- Task 4: Age Classification ---")
age = int(input("Enter age: "))

if age >= 0 and age <= 12:
    print("Category: Child")
elif age >= 13 and age <= 19:
    print("Category: Teenager")
elif age >= 20 and age <= 64:
    print("Category: Adult")
elif age >= 65:
    print("Category: Senior")
else:
    print("Invalid age")


# TASK 5: Simple Login System
print("\n--- Task 5: Simple Login System ---")
# Hardcoded valid credentials
ADMIN_USER = "admin"
ADMIN_PASS = "password123"

username_input = input("Enter username: ")
password_input = input("Enter password: ")

if username_input == ADMIN_USER and password_input == ADMIN_PASS:
    print("Login successful")
else:
    print("Invalid credentials")