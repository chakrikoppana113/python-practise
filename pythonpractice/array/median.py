arr=list(map(int,input().split()))
arr=sorted(arr)
n=len(arr)
if n%2==1:
    median=arr[n//2]
else:
    mid1=arr[n//2-1]
    mid2=arr[n//2]
    median=(mid1+mid2)/2

print(median)