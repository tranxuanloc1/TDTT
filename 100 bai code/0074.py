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
a=string.split()
for i in range(len(a)-1,-1,-1):
    print(a[i],end=" ")
