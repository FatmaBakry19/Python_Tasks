word = input("Enter a word :").lower()

if word==word[::-1]:
    print("YES")
else:
    print("NO")