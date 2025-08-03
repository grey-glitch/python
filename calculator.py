number1 = float(input("Enter your first number:"))
number2 = float(input("Enter your second number:"))
operation = input("Enter the operation (+, -, *, /): ")

result = None



if operation == '+':
    result = number1 + number2
elif operation == '-':
    result = number1 - number2
elif operation == '*':
    result = number1 * number2
elif operation == '/':
    result = number1 / number2
else:
    print("operation not recognized by system")

print("The result is:", result)
print("This is my simple calculator program!")




