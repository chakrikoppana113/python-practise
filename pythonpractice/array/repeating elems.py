arr = list(map(int,input("Enter array elements: ").split()))
freq = {}
for i in arr:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1
print("repeatings elements")
for i in freq:
    if freq[i]>1:
        print(i,end=' ')