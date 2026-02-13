num = int(input("Enter a number "))

if num%2 == 0:
    print("Even")
else:
    print("Odd")

n = int(input("Enter a number: "))

#  to check the numbers from 1 to n if even or odd

for i in range(1, n + 1):
    if i % 2 == 0:
        print(i, "is Even")
    else:
        print(i, "is Odd")

