number = [10, 20, 12, 40, 45, 50]

largest = 0
second = 0

for n in number:
    if n > largest:
        second = largest
        largest = n

    elif n > second and n != largest:
        second = n

print("Largest:", largest)
print("Second Largest:", second)