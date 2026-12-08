def nt(n):
    if n<2:
        return False
    if n==2:
        return True
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True
a=list(map(int,input().split()))
s=0
dem=0
for i in range(0,len(a)):
    if nt(a[i]):
        print(a[i],end=" ")
        dem+=1
        s+=a[i]
if dem==0:
    print("-")
print()
print(s)
        
