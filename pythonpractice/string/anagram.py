s1=input()
s2=input()
s1=s1.replace(" ","").lower()
s2=s2.replace(" ","").lower()
if len(s1)!=len(s2):
    print("not anagram")
elif sorted(s1)==sorted(s2):
    print("anagram")
else:
    print("not anagram")

