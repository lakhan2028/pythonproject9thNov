num = int(input("Enter a number: "))

if num <= 1:
    print("Number is not a prime number")

# elif num % 2 == 0:
#     print("Number is Prime")
else:
    for i in range(2,num+1):
        if num % i == 0:
            print("Number is not a prime number")
            break
        else:
            print("Number is Prime")
            break

