arr = list(map(int,input("Enter array elements: ").split()))
freq = {}
for i in arr:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1
print("after removing duplicates")
for key in freq:
    if freq[key]==1:
        print(key,end=' ')
        
