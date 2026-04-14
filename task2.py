list1=input("Enter first list").split()

list2=input("Enter second list").split()

diff=list(set(list1)^set(list2))

print("Different items :",diff)
