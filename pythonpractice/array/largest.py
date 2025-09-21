arr=list(map(int,input().split()))
largest=arr[0]
for i in arr:
    if largest > i:
        largest=i
print(largest)