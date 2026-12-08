m,n=map(int,input().split())
nt=[1]*(n+1)
nt[0]=0
nt[1]=0
check=False
for i in range(2,int(n**0.5)+1):
    if nt[i]==1:
        for j in range(i*2,n+1,i):
            nt[j]=0
for i in range(m,n+1):
    if nt[i]==1:
        print(i,end=" ")
        check=True
if check==False:print("-")
