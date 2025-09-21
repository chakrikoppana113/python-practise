s=input()
brc='[]{}()'
l=[]
for i in s:
    if i not in brc:
        l.appendi(i)
print("".join(l))
       