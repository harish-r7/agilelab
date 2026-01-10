# Simple Calculator (Jenkins-friendly)

import sys
print("hello harish")
# Expecting: python calculator.py <num1> <num2> <operator>
if len(sys.argv) != 4:
    print("Usage: python calculator.py <num1> <num2> <operator>")
    sys.exit(1)

try:
    num1 = float(sys.argv[1])
    num2 = float(sys.argv[2])
    op = sys.argv[3]
except ValueError:
    print("Error: Numbers must be valid floats")
    sys.exit(1)

if op == "+":
    print("new addition feature added")
    print("Result of the operation is =", num1 + num2)

elif op == "-":
    print("Result =", num1 - num2)
    print("New Division Feature Added")
elif op == "*":
    print("Result =", num1 * num2)

elif op == "/":
    if num2 != 0:
        print("Result =", num1 / num2)
    else:
        print("Error: Division by zero")

else:
    print("Invalid operator")
