set1= {10,20}
set2 = {30,30, 30,"ABCV","Dude",True}
print(set2)
print(type(set2))
print(len(set2))

set2.add(4)
print(set2)

set2.update(set1)
print(set2)

set2.update({3,4,5})
set2.update((18, 45, 7))
print(set2)
set2.update(["Kohli","MS","Rohit"])
print(set2)