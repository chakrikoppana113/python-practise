arr=list(map(int,input().split()))
smallest=arr[0]
for i in arr:
    if smallest > i:
        smallest=i
print(smallest)