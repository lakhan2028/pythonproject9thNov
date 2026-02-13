# if condition

# for i in range(1,11):
#     print("Square of",i,"is: ",i*i)
#     print("Cube of", i, "is: ", i * i *i)
# n = int(input("Enter a number: "))
# for i in range (1,n):
#     for j in range (0, i+1):
#         print("*")

# i = 10
# n = int(input("Enter a number: "))
# while i <= n * 10:
#     print(n)
#     n = n+1

lst = ["AMAN","Mahesh", 1, 20.8, True]
# # print(lst)
# # print("--------------------------------------------")
# # print(type(lst))
# # print("--------------------------------------------")
# # for i in lst:
# #     print(i)
#
# print(len(lst))
#
# lst.insert(1,"A")
# print(lst)
#
# lst.append("B")
# print(lst)
#
# lst.extend(["C","D", 1,2,2,False])
# print(lst)
#
#
# lst.pop()
# print(lst)
#
# # lst.pop(1)

# print(lst)
#
# lst1=lst.copy()
# print(lst1)
#
# # lst.remove("Mahesh")
# # print(lst)
#
# for i in range(0,len(lst)):
#     print(lst[i])

# n=lst.count("AMAN")
# print(n)

list = [50, 40, 30, 10, 20, 20.4, 20, 20, 30]
# print(type(list))
# list.sort()
# print(list)
#
# list.reverse()
# print(list)

# list.clear()


# del list
# print(list)

# print(list.count(20))

#
# list.insert(2, "AMIT")
# print(list)

# st = {"SAM", "RAM", "AAM"}
# print(st)
# lss = list(st)
# print(lss)


age = int(input("Enter your age: "))
has_ID = input("Enter if user has an ID? ")

if age>=25 and has_ID == "yes":
    print("Valid client with ID")
elif age>=25 and has_ID != "yes" :
    print("Valid client but no ID")
else:
    print("Client is not a valid member")

#

char  = input ("Enter any char: ")

match char:
    case 'a' | 'e' | 'i' | 'o' | 'u' |'A' | 'E' | 'I' | 'O' | 'U':
        print("Vowel")
    case '!' | '@' | '#' | '$' | '%' | '^' | '&' | '*' | '(' | ')':
        print("Symbol")
    case '1' | '2' | '3' | '4' | '5' | '6'| '7 ' | '8' | '9' | '0':
        print("Number")
    case _:
        print("Consonant")


