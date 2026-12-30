n = int(input("How many numbers? "))

even = 0
odd = 0

for i in range(n):
    num = int(input("Enter a number: "))

    if num % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1

print("Even numbers count:", even)
print("Odd numbers count:", odd)
