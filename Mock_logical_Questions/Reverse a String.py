# s = input("Enter a String: ")
# rev = ""
# for i in s:
#     rev = i + rev
#
# print(rev)


print("Using Index: ")

s1 = "Lakhan"

rev = ""

for i in range(len(s1)-1,-1,-1):
    rev = rev + s1[i]
print(rev)