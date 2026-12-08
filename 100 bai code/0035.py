m,n=map(int,input().split())
nt=[1]*(n+1)
nt[0]=0
nt[1]=0
for i in range(2,n+1):
    if nt[i]==1:
        for j in range(i*2,n+1,i):
            nt[j]=0
dem=0
s=0
for i in range(m,len(nt)):
    if nt[i]==1:
        dem+=1
        s+=i
if dem==0:
    print("-")
else:
    print(f"{(s/dem):.2f}")
