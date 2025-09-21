arr=list(map(int,input().split()))
n=len(arr)
sum=0
for i in arr:
    sum+=i
print(sum/n)