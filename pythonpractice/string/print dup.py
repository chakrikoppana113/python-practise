from collections import Counter

string = input("Enter a string: ")
freq = Counter(string)

print("Duplicate characters:")
for char, count in freq.items():
    if count > 1:
        print(char)
