arr=[1,2,3,4,5,6,7,8,9]
k=4
n=len(arr)
r=[0]*n
for i in range(n):
    r[i]=arr[(i+k)%n]
arr[:]=r[:]
print(arr)