s=input()
freq={}
for i in s:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1

max_char = max(freq, key=freq.get)   
print(max_char)