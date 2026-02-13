a = int(input("Enter a number: "))
b = int(input("Enter another number: "))

try:
    print("Try block")
    div = a/b

except Exception as e:
    print(e)
    print("Except block")

finally:
    print("Finally block")

