numbers = [1, 2, 3, 4, 5, 6, 7]

result = []

for num in numbers:
    if num % 2 != 0:
        result.append(num ** 3)

print("Cubes of Odd Numbers:", result)