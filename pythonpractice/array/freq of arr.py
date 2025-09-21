
arr = list(map(int,input("Enter array elements: ").split()))
freq = {}
for i in arr:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1
print("Frequency of each element:")
for key in freq:
    print(key, ":", freq[key])
