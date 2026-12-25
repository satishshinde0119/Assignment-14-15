numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even = list(filter(lambda x: x % 2 == 0, numbers))

count = len(even)

print("Even numbers:", even)
print("Count of even numbers:", count)