minimum = lambda a, b: a if a < b else b

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Minimum number is:", minimum(num1, num2))