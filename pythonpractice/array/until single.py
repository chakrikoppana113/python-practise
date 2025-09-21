def single(n):
    if n<10:
            return n
    else:
        ans=0
        for i in str(n):
            ans+=int(i) 
        return single(ans)
n=int(input())
print(single(n))