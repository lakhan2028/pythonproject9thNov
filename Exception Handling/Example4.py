a = int(input("Enter a number: "))
b = int(input("Enter another number: "))

try:
    print("Try block")
    div = a/b

finally:
    print("Finally block")

print("Code printed")