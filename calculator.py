print("Welcome to Peace's Calculator!")
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print ("Choose operation: + - * /")
op = input("Enter operation: ")
if op == "+":
    print("Result:", num1 + num2)
elif op == "-":
    print ("Result:", num1 - num2)
elif op == "*":
    print ("Result:", num1 * num2)
elif op == "/":
    if num2 == 0:
        print ("Error: Cannot divide by zero!")
    else:
        print("Result:", num1 / num2)
else: 
    print("Invalid operation!")