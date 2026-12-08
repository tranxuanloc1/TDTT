s=input().strip()
string=''
count=0
for i in range(len(s)):
    if s[i]==" ":count+=1
    if count>=2:
        count-=1
        continue
    string+=s[i]
    if s[i]!=" ":count=0
string=string[0].upper()+string[1:]
print(string)
