s=input().strip()
string=''
count=0
for i in range(len(s)):
    if s[i]==" ":count+=1
    if count>=2:
        count-=1
        continue
    print(s[i].lower(),end="")
    if s[i]!=" ":count=0
