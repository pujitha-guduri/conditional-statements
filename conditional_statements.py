# Voting Eligibility Program
age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")


# Grade Calculator Program
marks = int(input("Enter your percentage: "))

if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
else:
    print("Grade F")


# Simple Calculator Program
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
choice = input("Enter operation (+,-,*,/): ")

if choice == "+":
    print("Result =", num1 + num2)
elif choice == "-":
    print("Result =", num1 - num2)
elif choice == "*":
    print("Result =", num1 * num2)
elif choice == "/":
    print("Result =", num1 / num2)
else:
    print("Invalid operation")


# Odd or Even Program
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")