list = [10,30, 20, 40, 50, 44]

print("Before sorting:", list)

list.sort()
print("After sorting:", list)

print("Sorting list in reverse order:", list)
# list.sort(reverse=True)
# print("After sorting:", list)
for i in range(len(list)-1,-1,-1):
    print(list[i])
