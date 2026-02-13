a = int(input("Enter a number: "))
b = int(input("Enter another number: "))

try:
    print("Try block")
    div = a/b

except ZeroDivisionError as e:
    print(e)
    print("Except block")

except ValueError as e:
    print(e)
    print("Except block")

except Exception as e:
    print(e)
    print("Except block")

finally:
    print("Finally block")

print("Code printed")