s=input()
vowels='aeiouAEIOU'
vowel_count=0
cons_count=0
space_count=0
for i in s:
    if i in vowels:
        vowel_count+=1
    elif i.isalpha():
        cons_count += 1
    elif i.isspace():
        space_count += 1
print("vowels count :",vowel_count)
print("consonent count :",cons_count)
print("spaces count :",space_count)