s=input().strip()
string=''
count=0
for i in range(len(s)):
    if s[i]==" ":count+=1
    if count>=2:
        count-=1
        continue
    string+=s[i].lower()
    if s[i]!=" ":count=0
a={}
for i in string:
    if i not in a:
        a[i]=1
    else:
        a[i]+=1
vi_tri=None
dem_max=1
for i in a:
    if a[i]>dem_max:
        vi_tri=i
        dem_max=a[i]
print(f"{vi_tri}:{dem_max}")
