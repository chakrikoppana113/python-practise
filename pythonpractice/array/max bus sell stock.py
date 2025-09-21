arr=[7, 10, 1, 3, 6, 9, 2]
n=len(arr)
minval=arr[0]
ans=0
for i in range(n):
    ans=max(ans,arr[i]-minval)
    minval=min(minval,arr[i])
print(ans)