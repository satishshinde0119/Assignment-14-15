words = ["apple", "banana", "cat", "orange", "dog", "mango"]

result = list(filter(lambda x: len(x) > 5, words))

print("Original list:", words)
print("Result:", result)