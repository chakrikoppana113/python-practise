s=input()
vowels='aeiouAEIOU'
without_vowel=[]
for i in s:
    if i not in vowels:
        without_vowel.append(i)
print("".join(without_vowel))
