maximum = lambda a, b: a if a > b else b

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Maximum number is:", maximum(num1, num2))