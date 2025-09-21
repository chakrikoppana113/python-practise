s=input()
word=s.split()
result=[]
for i in word:
    if len(word)==0:
        result.append(i)
    else:
        first=i[0].upper()
        middel=i[1:-1]
        last=i[-1].upper()
        result.append(first+middel+last)
print(" ".join(result))