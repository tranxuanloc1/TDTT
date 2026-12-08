s=input().strip()
dem=0
check=False
for i in range(len(s)-1):
    if s[i]!=" " and s[i+1]==" " and check==False:
        check=True
        dem+=1
    if (s[i+1]!=" " and s[i]==" "):
        dem+=1
print(dem)
